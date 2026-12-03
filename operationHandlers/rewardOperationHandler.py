from helpers.functions import connect
from pymysql import MySQLError
 
 
def monthlyReward(year, month):
    conn = connect()
 
    with conn:
        with conn.cursor() as cursor:
            try:
                sql = """
                    SELECT
                        customerID,
                        SUM(totalAmount) AS totalSpent
                    FROM `Transaction`
                    WHERE YEAR(date) = %s
                    AND MONTH(date) = %s
                    GROUP BY customerID
                    ORDER BY totalSpent DESC;
                """
 
                cursor.execute(sql, (year, month))
                results = cursor.fetchall()
 
                for result in results:
                    print("Customer ID:", result[0])
                    print("Total spent:", result[1])
                    print("\n\n\n\n")
                return results
 
            except MySQLError as e:
                conn.rollback()
                print("Failed:", e)
                return []
 
 
def quarterlyReward(year, quarter):
    conn = connect()
 
    with conn:
        with conn.cursor() as cursor:
            try:
                sql = """
                    SELECT
                        staffID,
                        COUNT(transactionID) AS totalTransactions
                    FROM `Transaction`
                    WHERE YEAR(date) = %s
                    AND QUARTER(date) = %s
                    GROUP BY staffID
                    ORDER BY totalTransactions DESC;
                """
 
                cursor.execute(sql, (year, quarter))
                results = cursor.fetchall()
 
                for result in results:
                    print("Staff ID:", result[0])
                    print("Total transactions:", result[1])
 
                return results
 
            except MySQLError as e:
                conn.rollback()
                print("Failed:", e)
                return []