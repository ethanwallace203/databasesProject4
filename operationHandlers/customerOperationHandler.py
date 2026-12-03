from helpers.functions import connect
from helpers.types import Member, Customer
from pymysql import MySQLError
from operationHandlers.crudFactory import crudInsert, crudUpdate, crudSelect, crudDelete

def createCustomer(fields: Customer):
    customerInsert = crudInsert("CUSTOMER")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                customerInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def createMember(fields: Member):
    memberInsert = crudInsert("MEMBER")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                memberInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update(fields: Member, key_dic):
    MemberUpdate = crudUpdate("MEMBER")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                MemberUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete(key_dic):
    MemberDelete = crudDelete("MEMBER")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                MemberDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select(columns, key_dic, conjunction):
    MemberSelect = crudSelect("MEMBER")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return MemberSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []

def createCustomerReport(customerId, startDate, endDate):
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            sql = """SELECT 
                        SUM(totalAmount) AS customer_spend_summary
                    FROM 
                        Transaction
                    WHERE 
                        customerID = %s AND date BETWEEN %s AND %s;
            """
            cursor.execute(sql, (customerId, startDate, endDate))
            return cursor.fetchall()

