from helpers.functions import connect
from helpers.types import Product
from pymysql import MySQLError
from operationHandlers.crudFactory import crudInsert, crudUpdate, crudSelect, crudDelete


def create(fields: Product):
    ProductInsert = crudInsert("PRODUCT")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                ProductInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update(fields: Product, key_dic):
    ProductUpdate = crudUpdate("PRODUCT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                ProductUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete(key_dic):
    ProductDelete = crudDelete("PRODUCT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                ProductDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select(columns, key_dic, conjunction):
    ProductSelect = crudSelect("PRODUCT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return ProductSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
