from helpers.functions import connect
from helpers.types import Member, Customer
from pymysql import MySQLError
from operationHandlers.crudFactory import insert, update, delete, select 

def create_customer(fields: Customer):
    customerInsert = insert("CUSTOMER")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                customerInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def create_member(fields: Member):
    customerInsert = insert("CUSTOMER")
    memberInsert = insert("MEMBER")
    customer = Customer(customerID=fields.customerID)
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                customerInsert(cursor, customer)
                memberInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update_customer(fields: Member, key_dic):
    MemberUpdate = update("MEMBER")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                MemberUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete_customer(key_dic):
    MemberDelete = delete("MEMBER")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                MemberDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select_customer(key_dic, columns, conjunction):
    MemberSelect = select("MEMBER")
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
