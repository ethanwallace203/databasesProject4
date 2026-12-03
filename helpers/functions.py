import pymysql


def connect():
    conn = pymysql.connect(
        host="localhost", user="root", password="root", database="MuskieCo"
    )
    return conn

def boolChoice(prompt):
    while True:
        choice = input(F"{prompt} (y/n)").lower()
        if choice == "y":
            return True
        if choice == "n":
           return False
        print("choice must be y or n")
