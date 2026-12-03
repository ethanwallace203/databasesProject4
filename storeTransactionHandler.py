"""
storeTransactionHandler.py

This file handles recording a new sale at checkout. This is the "record a
new transaction" operation from the billing and transactions part of the
project.

A note on how this file is commented: the quoted blocks under each
function are called "docstrings." They explain what the function does,
what you need to give it, and what you get back -- think of them as
instructions for anyone who wants to use the function without having to
read every line inside it. The short lines that start with "#" are
regular comments, and those are there to explain why a certain line of
code is written the way it is, especially the tricky parts.

One sale actually touches four different tables at once:
    - Transaction (one row: who bought something, where, when, and the total)
    - TransactionItem (one row for each product that was bought)
    - Discount (checked for each product, in case it's on sale)
    - Stock (reduced for each product that was bought)

All four of those need to succeed together, or none of them should happen
at all. For example, if we run out of stock partway through ringing
someone up, we don't want half a sale saved in the database. To make that
possible, everything below runs inside one single database transaction:
we open one connection, start it with conn.begin(), and only save
everything for good with conn.commit() once every single step has worked.
If anything fails along the way, we call conn.rollback() instead, which
throws out all of it, like it never happened.
"""

from decimal import Decimal

from helpers.functions import connect
from helpers.types import Transaction, TransactionItem
from pymysql import MySQLError
from crudFactory import insert
from inventoryOperationHandler import decreaseInventory, InsufficientStock


def _getActivePrice(cursor, productID, saleDate):
    """
    Figures out what price to actually charge for one unit of a product,
    checking whether a discount applies on the given date.

    How discounts work, based on the Discount table in startup.sql:
        - discountInt is just a number.
        - isRate tells us what that number means: if isRate is true, the
          number is a percentage off (so 10 means 10% off). If isRate is
          false, the number is a flat dollar amount off (so 2 means $2.00
          off). We figured this out by looking at the sample data in
          seedData.sql.
        - dateValidity is the last day the discount is still good. So the
          discount only applies if the sale date is on or before that
          date.

    Parameters:
        cursor: the database cursor we're already using for this sale.
        productID (int): which product we're pricing.
        saleDate (date): the date of the sale, used to check if a
            discount is still valid.

    Returns:
        The price to charge for one unit, or None if the product doesn't
        exist in the database at all.
    """
    cursor.execute(
        "SELECT sellPrice FROM Product WHERE productID = %s", (productID,)
    )
    row = cursor.fetchone()
    if row is None:
        # No such product, so there's nothing to price.
        return None
    sellPrice = row[0]

    cursor.execute(
        "SELECT discountInt, isRate FROM Discount "
        "WHERE productID = %s AND dateValidity >= %s",
        (productID, saleDate),
    )
    discountRow = cursor.fetchone()
    if discountRow is None:
        # No discount found for this product right now, so just use the
        # regular price.
        return sellPrice

    discountInt, isRate = discountRow
    if isRate:
        # It's a percentage discount, like 10% off.
        discountedPrice = sellPrice * (Decimal(100) - Decimal(discountInt)) / Decimal(100)
    else:
        # It's a flat dollar amount off, like $2 off.
        discountedPrice = sellPrice - Decimal(discountInt)

    # Just in case a flat discount is bigger than the price itself, don't
    # let the price go below zero.
    if discountedPrice < 0:
        discountedPrice = Decimal("0.00")

    return discountedPrice.quantize(Decimal("0.01"))


def recordTransaction(transactionID, storeID, customerID, staffID, saleDate, items):
    """
    Records one full sale from start to finish: figures out the price of
    each item (discount included), adds everything up, saves the
    transaction and its items, and takes the purchased amount out of
    stock. All of this happens together as one all-or-nothing operation.

    Parameters:
        transactionID (int): a unique ID for this sale.
        storeID (int): the store where the sale is happening.
        customerID (int): the customer making the purchase. Every sale
            needs a customer ID, even if they aren't a member.
        staffID (int): the cashier ringing up the sale.
        saleDate (date): the date of the sale.
        items (list[tuple[int, int]]): the products being bought, as a
            list of (productID, quantity) pairs.

    Returns:
        The total price of the sale if everything worked.
        None if anything went wrong (not enough stock, a product that
        doesn't exist, or some other database problem). If None is
        returned, nothing from this sale was saved.
    """
    if not items:
        print("Failed: a transaction must include at least one item")
        return None

    conn = connect()
    with conn:
        try:
            # Everything from here down is treated as one single step.
            # We don't save anything until every part of it has worked.
            conn.begin()
            with conn.cursor() as cursor:
                total = Decimal("0.00")
                itemRows = []

                for productID, quantity in items:
                    if quantity <= 0:
                        print(f"Failed: quantity for product {productID} must be positive")
                        conn.rollback()
                        return None

                    unitPrice = _getActivePrice(cursor, productID, saleDate)
                    if unitPrice is None:
                        print(f"Failed: product {productID} does not exist")
                        conn.rollback()
                        return None

                    total += unitPrice * quantity
                    itemRows.append((productID, quantity))

                    # We pass our own cursor into decreaseInventory so
                    # that taking stock away is treated as part of this
                    # same sale, instead of being saved separately on its
                    # own. If there isn't enough stock, this will raise
                    # an error and we'll cancel the whole sale below.
                    decreaseInventory(storeID, productID, quantity, cursor=cursor)

                # Now that every item has a price and the stock has been
                # checked, save the main transaction record.
                transactionInsert = insert("Transaction")
                transactionInsert(
                    cursor,
                    Transaction(
                        transactionID=transactionID,
                        customerID=customerID,
                        staffID=staffID,
                        storeID=storeID,
                        date=saleDate,
                        totalAmount=total,
                    ),
                )

                # Save one row per item that was purchased.
                itemInsert = insert("TransactionItem")
                for productID, quantity in itemRows:
                    itemInsert(
                        cursor,
                        TransactionItem(
                            transactionID=transactionID,
                            productID=productID,
                            quantity=quantity,
                        ),
                    )

            # Everything worked, so make all of it permanent at once.
            conn.commit()
            return total

        except InsufficientStock as e:
            # Not enough stock for one of the items, so cancel the whole
            # sale instead of only part of it.
            conn.rollback()
            print("Failed: ", e)
            return None
        except MySQLError as e:
            # Some other database problem came up, so cancel the sale
            # the same way.
            conn.rollback()
            print("Failed: ", e)
            return None
