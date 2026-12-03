def getStock(cursor, storeID, productID):
    cursor.execute(
        "SELECT quantity FROM Stock WHERE storeID = %s AND productID = %s",
        (storeID, productID),)
    row = cursor.fetchone()
    return row[0] if row else 0


def addStock(cursor, storeID, productID, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")

    cursor.execute(
        "SELECT quantity FROM Stock WHERE storeID = %s AND productID = %s",
        (storeID, productID),
    )
    row = cursor.fetchone()

    if row:
        cursor.execute(
            "UPDATE Stock SET quantity = quantity + %s "
            "WHERE storeID = %s AND productID = %s",
            (amount, storeID, productID),
        )
    else:
        cursor.execute(
            "INSERT INTO Stock (storeID, productID, quantity) VALUES (%s, %s, %s)",
            (storeID, productID, amount),
        )


def removeStock(cursor, storeID, productID, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    cursor.execute(
        "UPDATE Stock SET quantity = quantity - %s "
        "WHERE storeID = %s AND productID = %s AND quantity >= %s",
        (amount, storeID, productID, amount),
    )
    if cursor.rowcount == 0:
        raise ValueError("not enough stock")