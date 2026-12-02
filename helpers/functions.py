import pymysql


def connect():
    conn = pymysql.connect(
        host="localhost", user="root", password="root", database="MuskyCo"
    )
    return conn
