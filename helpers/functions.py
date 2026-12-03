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

def printTable(columns, rows):
    rows = [[str(v) for v in row] for row in rows]
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h)
              for i, h in enumerate(columns)]
    line = "  ".join(h.ljust(w) for h, w in zip(columns, widths))
    print(line)
    print("-" * len(line))
    for row in rows:
        print("  ".join(v.ljust(w) for v, w in zip(row, widths)))