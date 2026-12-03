from helpers.functions import connect
from helpers.types import Product
from pymysql import MySQLError
from operationHandlers.crudFactory import insert, update, delete, select 


def create_product(fields: Product):
    ProductInsert = insert("PRODUCT")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                ProductInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update_product(fields: Product, key_dic):
    ProductUpdate = update("PRODUCT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                ProductUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete_product(key_dic):
    ProductDelete = delete("PRODUCT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                ProductDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select_product(key_dic, columns, conjunction):
    ProductSelect = select("PRODUCT")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return ProductSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
