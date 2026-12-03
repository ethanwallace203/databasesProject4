from helpers.functions import connect
from helpers.types import Store
from pymysql import MySQLError
from operationHandlers.crudFactory import crudInsert, crudUpdate, crudSelect, crudDelete

def create(fields: Store):
    StoreInsert = crudInsert("Store")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                StoreInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update(fields: Store, key_dic):
    StoreUpdate = crudUpdate("Store")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StoreUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete(key_dic):
    StoreDelete = crudDelete("Store")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StoreDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select(columns, key_dic, conjunction):
    StoreSelect = crudSelect("Store")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return StoreSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
