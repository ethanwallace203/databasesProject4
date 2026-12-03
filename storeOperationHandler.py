from helpers.functions import connect
from helpers.types import Store
from pymysql import MySQLError
from crudFactory import insert, update, delete, select 


def create_store(fields: Store):
    StoreInsert = insert("Store")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                StoreInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update_store(fields: Store, key_dic):
    StoreUpdate = update("Store")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StoreUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete_store(key_dic):
    StoreDelete = delete("Store")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StoreDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select_store(key_dic, columns, conjunction):
    StoreSelect = select("Store")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return StoreSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
