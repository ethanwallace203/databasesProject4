from helpers.functions import connect
from helpers.types import Staff
from pymysql import MySQLError
from operationHandlers.crudFactory import insert, update, delete, select 


def create_staff(fields: Staff):
    StaffInsert = insert("STAFF")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                StaffInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update_staff(fields: Staff, key_dic):
    StaffUpdate = update("STAFF")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StaffUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete_staff(key_dic):
    StaffDelete = delete("STAFF")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StaffDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select_staff(key_dic, columns, conjunction):
    StaffSelect = select("STAFF")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return StaffSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
