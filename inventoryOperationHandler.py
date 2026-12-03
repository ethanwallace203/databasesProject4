
from helpers.functions import connect
from helpers.types import Stock
from pymysql import MySQLError
from crudFactory import insert, update, delete, select


class InsufficientStock(Exception):
    def __init__(self, storeID, productID, amountRequested):
        self.storeID = storeID
        self.productID = productID
        self.amountRequested = amountRequested
        super().__init__(
            f"Insufficient stock for product {productID} at store {storeID}: "
            f"requested {amountRequested}"
        )


def create_inventory(fields: Stock):
    StockInsert = insert("Stock")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                StockInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update_inventory(fields: Stock, key_dic):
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


def delete_inventory(key_dic):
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


def select_inventory(key_dic, columns, conjunction):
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
    if amount <= 0:
        print("Failed: amount to add must be positive")
        return False

    sql = """
        INSERT INTO Stock (storeID, productID, quantity)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE quantity = quantity + VALUES(quantity)
    """

    if cursor is not None:
        cursor.execute(sql, (storeID, productID, amount))
        return True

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
    if amount <= 0:
        print("Failed: amount to remove must be positive")
        return False

    sql = """
        UPDATE Stock
        SET quantity = quantity - %s
        WHERE storeID = %s AND productID = %s AND quantity >= %s
    """

    if cursor is not None:
        cursor.execute(sql, (amount, storeID, productID, amount))
        if cursor.rowcount == 0:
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
