
from decimal import Decimal

from helpers.functions import connect
from helpers.types import Transaction, TransactionItem
from pymysql import MySQLError
<<<<<<< HEAD:storeOperationHandler.py
from crudFactory import insert
from inventoryOperationHandler import decreaseInventory, InsufficientStock
=======
from operationHandlers.crudFactory import insert, update, delete, select 
>>>>>>> 45c3261b9dc1f734b3b798e39ae74c5b09ed29f4:operationHandlers/storeOperationHandler.py


def _getActivePrice(cursor, productID, saleDate):
    cursor.execute(
        "SELECT sellPrice FROM Product WHERE productID = %s", (productID,)
    )
    row = cursor.fetchone()
    if row is None:
        return None
    sellPrice = row[0]

    cursor.execute(
        "SELECT discountInt, isRate FROM Discount "
        "WHERE productID = %s AND dateValidity >= %s",
        (productID, saleDate),
    )
    discountRow = cursor.fetchone()
    if discountRow is None:
        return sellPrice

    discountInt, isRate = discountRow
    if isRate:
        discountedPrice = sellPrice * (Decimal(100) - Decimal(discountInt)) / Decimal(100)
    else:
        discountedPrice = sellPrice - Decimal(discountInt)

    if discountedPrice < 0:
        discountedPrice = Decimal("0.00")

    return discountedPrice.quantize(Decimal("0.01"))


def recordTransaction(transactionID, storeID, customerID, staffID, saleDate, items):
    if not items:
        print("Failed: a transaction must include at least one item")
        return None

    conn = connect()
    with conn:
        try:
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

                    decreaseInventory(storeID, productID, quantity, cursor=cursor)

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

            conn.commit()
            return total

        except InsufficientStock as e:
            conn.rollback()
            print("Failed: ", e)
            return None
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)
            return None
