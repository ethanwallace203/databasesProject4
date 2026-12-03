"""
inventoryOperationHandler.py

This file handles everything related to the Stock table, which keeps
track of how much of each product a store has on hand.

A note on how this file is commented: the quoted blocks you see under
each class and function are called "docstrings." They explain what a
piece of code does, what you need to give it, and what you get back. The
short lines that start with "#" are regular comments. We use those to
explain why a specific line of code is written the way it is, especially
in spots that aren't obvious just from reading the code on its own.

This file covers:
    - basic add / change / remove / look-up operations for stock rows
    - adding stock when new products arrive or get returned
    - removing stock when something is purchased
    - looking up how much of a product is in stock, by store or overall
"""

from helpers.functions import connect
from helpers.types import Stock
from pymysql import MySQLError
from crudFactory import insert, update, delete, select


class InsufficientStock(Exception):
    """
    This is a custom error we made for one specific situation: when we are
    in the middle of recording a sale (in storeTransactionHandler.py) and
    there isn't enough stock to cover what's being purchased.

    We only raise this error when the sale is being handled as one big
    step. If this file is being used on its own (like from the inventory
    menu), running low on stock is instead just printed out as a message,
    the same way the rest of the operations in this file report problems.
    """
    def __init__(self, storeID, productID, amountRequested):
        self.storeID = storeID
        self.productID = productID
        self.amountRequested = amountRequested
        super().__init__(
            f"Insufficient stock for product {productID} at store {storeID}: "
            f"requested {amountRequested}"
        )


def create(fields: Stock):
    """
    Adds a brand new stock row. Use this the first time a store starts
    carrying a certain product.

    Parameters:
        fields (Stock): needs a storeID and productID, plus a starting
            quantity if you have one.

    Returns:
        Nothing. If something goes wrong (like that product/store
        combination already exists), it just prints what happened.
    """
    StockInsert = insert("Stock")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                StockInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            # Something went wrong, so undo anything that was about to be
            # saved and let the user know instead of crashing the program.
            conn.rollback()
            print("Failed: ", e)


def update(fields: Stock, key_dic):
    """
    Changes one or more values on an existing stock row. This is mainly
    for fixing a quantity by hand, like after someone counts the shelves.

    Parameters:
        fields (Stock): the new values you want to set.
        key_dic (dict): tells the database which row to change, usually
            the storeID and productID.

    Returns:
        Nothing. Prints a message if the update didn't work.
    """
    StockUpdate = update("Stock")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StockUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete(key_dic):
    """
    Deletes a stock row completely. Use this if a store stops carrying a
    product entirely.

    Parameters:
        key_dic (dict): identifies which row to remove, usually the
            storeID and productID.

    Returns:
        Nothing. Prints a message if the delete didn't work.
    """
    StockDelete = delete("Stock")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StockDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def select(key_dic, columns, conjunction):
    """
    A general-purpose way to search the Stock table, built using the
    shared search tool the team made (crudFactory). Good for loose
    searches, but not the best choice for finding an exact store or
    product number -- use the two search functions near the bottom of
    this file for that instead.

    Parameters:
        key_dic (dict): what to search for, column by column.
        columns (list[str]): which columns you want back.
        conjunction (list[str]): how to combine multiple search terms
            (AND / OR).

    Returns:
        A list of matching rows, or an empty list if nothing was found
        or something went wrong.
    """
    StockSelect = select("Stock")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return StockSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []


def increaseInventory(storeID, productID, amount, cursor=None):
    """
    Adds stock for a product at a store. Use this for new shipments
    arriving or a customer returning an item.

    If the store has never carried this product before, a new row is
    created for it automatically. If the store already has some, the
    amount is just added onto what's already there.

    Parameters:
        storeID (int): which store is getting more stock.
        productID (int): which product is being added.
        amount (int): how many units to add. Has to be a positive number.
        cursor: you normally don't need to worry about this one. It only
            gets used when this function is called from inside a bigger
            operation (like recording an entire sale), so that this step
            can be grouped together with other steps and all saved (or
            all undone) at once.

    Returns:
        True if it worked, False if it didn't.
    """
    if amount <= 0:
        print("Failed: amount to add must be positive")
        return False

    # This single SQL statement either creates the row (if it's the
    # store's first time carrying this product) or adds to the existing
    # quantity. Doing it in one step avoids a situation where two people
    # restocking at the same time accidentally overwrite each other.
    sql = """
        INSERT INTO Stock (storeID, productID, quantity)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE quantity = quantity + VALUES(quantity)
    """

    if cursor is not None:
        # We were handed someone else's cursor, which means we're part of
        # a bigger operation. Just run our part and let whoever called us
        # decide when to save everything.
        cursor.execute(sql, (storeID, productID, amount))
        return True

    # Otherwise, we're running on our own, so we handle our own saving.
    conn = connect()
    with conn:
        with conn.cursor() as ownCursor:
            try:
                ownCursor.execute(sql, (storeID, productID, amount))
                conn.commit()
                return True
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return False


def decreaseInventory(storeID, productID, amount, cursor=None):
    """
    Removes stock for a product at a store. Use this when a purchase
    happens.

    Parameters:
        storeID (int): which store is losing stock.
        productID (int): which product is being sold.
        amount (int): how many units to remove. Has to be a positive
            number.
        cursor: same idea as in increaseInventory above -- only used when
            this is part of a larger operation, like recording a sale.
            In that case, if there isn't enough stock, this function will
            raise the InsufficientStock error defined at the top of this
            file instead of just printing a message, so the whole sale
            can be cancelled together.

    Returns:
        True if there was enough stock and it was removed successfully.
        False if there wasn't enough stock or something else went wrong
        (only when running on its own, not as part of a bigger operation).
    """
    if amount <= 0:
        print("Failed: amount to remove must be positive")
        return False

    # Checking that there's enough stock and subtracting happen in the
    # very same statement. This matters because if two purchases happened
    # at the exact same time, we don't want the stock number to
    # accidentally go negative.
    sql = """
        UPDATE Stock
        SET quantity = quantity - %s
        WHERE storeID = %s AND productID = %s AND quantity >= %s
    """

    if cursor is not None:
        cursor.execute(sql, (amount, storeID, productID, amount))
        if cursor.rowcount == 0:
            # Nothing changed, which means there wasn't enough stock (or
            # the row didn't exist at all). Let the bigger operation know
            # so it can cancel everything, not just this one step.
            raise InsufficientStock(storeID, productID, amount)
        return True

    conn = connect()
    with conn:
        with conn.cursor() as ownCursor:
            try:
                ownCursor.execute(sql, (amount, storeID, productID, amount))
                if ownCursor.rowcount == 0:
                    conn.rollback()
                    print("Failed: insufficient stock or no matching stock record")
                    return False
                conn.commit()
                return True
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return False


def searchInventoryByStore(storeID):
    """
    Shows everything one store currently has in stock.

    Parameters:
        storeID (int): the store you want to check.

    Returns:
        A list of rows, each with a product ID, product name, and how
        many are in stock. Empty list if nothing was found.
    """
    # We join with the Product table so we can show the product's name
    # instead of just a number that wouldn't mean much on its own.
    sql = """
        SELECT s.productID, p.productName, s.quantity
        FROM Stock s
        JOIN Product p ON s.productID = p.productID
        WHERE s.storeID = %s
    """
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                cursor.execute(sql, (storeID,))
                return cursor.fetchall()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []


def searchInventoryByProduct(productID):
    """
    Shows how much of one product is in stock, store by store.

    Parameters:
        productID (int): the product you want to check.

    Returns:
        A list of rows, each with a store ID and how many units that
        store has. Empty list if nothing was found.
    """
    sql = """
        SELECT storeID, quantity
        FROM Stock
        WHERE productID = %s
    """
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                cursor.execute(sql, (productID,))
                return cursor.fetchall()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
