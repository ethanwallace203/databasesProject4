from helpers.functions import connect
from helpers.types import Discount
from pymysql import MySQLError
from operationHandlers.crudFactory import crudInsert, crudUpdate, crudSelect, crudDelete


def create(fields: Discount):
    DiscountInsert = crudInsert("DISCOUNT")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                DiscountInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update(fields: Discount, key_dic):
    DiscountUpdate = crudUpdate("DISCOUNT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                DiscountUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete(key_dic):
    DiscountDelete = crudDelete("DISCOUNT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                DiscountDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select(columns, key_dic, conjunction):
    DiscountSelect = crudSelect("DISCOUNT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return DiscountSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
