from helpers.functions import connect
from helpers.types import Staff
from pymysql import MySQLError
from operationHandlers.crudFactory import crudInsert, crudUpdate, crudSelect, crudDelete


def create(fields: Staff):
    StaffInsert = crudInsert("STAFF")
    conn = connect()
    with conn:
        try:
            with conn.cursor() as cursor:
                StaffInsert(cursor, fields)
            conn.commit()
        except MySQLError as e:
            conn.rollback()
            print("Failed: ", e)


def update(fields: Staff, key_dic):
    StaffUpdate = crudUpdate("STAFF")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StaffUpdate(cursor, fields, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)


def delete(key_dic):
    StaffDelete = crudDelete("STAFF")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                StaffDelete(cursor, key_dic)
                conn.commit()
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)

def select(columns, key_dic, conjunction):
    StaffSelect = crudSelect("STAFF")
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            try:
                return StaffSelect(cursor, key_dic, columns, conjunction)
            except MySQLError as e:
                conn.rollback()
                print("Failed: ", e)
                return []
