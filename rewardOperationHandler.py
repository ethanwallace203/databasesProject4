from helpers.functions import connect
from pymysql import MySQLError
from datetime import date


def getQuarterDates(year, quarter):

    quarters = {
        1: (1, 4),
        2: (4, 7),
        3: (7, 10),
        4: (10, 13)
    }

    startMonth, endMonth = quarters[quarter]

    startDate = date(year, startMonth, 1)

    if endMonth == 13:
        endDate = date(year + 1, 1, 1)
    else:
        endDate = date(year, endMonth, 1)

    return startDate, endDate


def quarterlyReward(year, quarter):

    startDate, endDate = getQuarterDates(year, quarter)

    sql = """
        SELECT
            M.customerID,
            M.name,
            SUM(T.totalAmount) AS total_amount_spent,
            (SUM(T.totalAmount) * 0.02) AS reward_points_earned
        FROM MEMBER M
        JOIN Transaction T
            ON M.customerID = T.customerID
        WHERE T.date >= %s AND T.date < %s
        GROUP BY M.customerID, M.name;
    """

    conn = connect()

    with conn:
        with conn.cursor() as cursor:
            try:
                cursor.execute(sql, (startDate, endDate))
                return cursor.fetchall()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []


def monthlyReward(year, month):

    startDate = date(year, month, 1)

    if month == 12:
        endDate = date(year + 1, 1, 1)
    else:
        endDate = date(year, month + 1, 1)

    sql = """
        SELECT
            M.customerID,
            M.name,
            SUM(T.totalAmount) AS total_amount_spent,
            (SUM(T.totalAmount) * 0.02) AS reward_points_earned
        FROM MEMBER M
        JOIN Transaction T
            ON M.customerID = T.customerID
        WHERE T.date >= %s AND T.date < %s
        GROUP BY M.customerID, M.name;
    """

    conn = connect()

    with conn:
        with conn.cursor() as cursor:
            try:
                cursor.execute(sql, (startDate, endDate))
                return cursor.fetchall()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []

            
def  reward(customerId):
    sql = """SELECT
                name, rewardsPoints 
            FROM 
                MEMBER
            WHERE
                customerID = %s;
    """
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                cursor.execute(sql, (customerId,))
                return cursor.fetchall()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []