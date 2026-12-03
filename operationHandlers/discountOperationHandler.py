from helpers.functions import connect
from helpers.types import Discount
from pymysql import MySQLError
from operationHandlers.crudFactory import insert, update, delete, select 


def create_discount(fields: Discount):
    DiscountInsert = insert("DISCOUNT")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                DiscountInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def add_discount(fields: Discount, key_dic):
    DiscountUpdate = update("DISCOUNT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                DiscountUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete_discount(key_dic):
    DiscountDelete = delete("DISCOUNT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                DiscountDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select_discount(key_dic, columns, conjunction):
    DiscountSelect = select("DISCOUNT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return DiscountSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
