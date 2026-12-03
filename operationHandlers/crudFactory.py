import dataclasses


def insert(table):
    def newInsert(cursor, data):
        sql, valueTuple = insertBuilder(data, table)
        cursor.execute(sql, valueTuple)
    return newInsert


def insertBuilder(data, table):
    fieldList = [
        f.name for f in dataclasses.fields(data) if getattr(data, f.name) is not None
    ] #columns you wish to insert into
    if not fieldList:
        raise ValueError("nothing to insert")
    valueTuple = tuple([getattr(data, f) for f in fieldList]) #Values to insert into the columns
    placeHolderString = ", ".join(["%s"] * len(fieldList))
    columnString = ", ".join(fieldList)
    return f"INSERT INTO {table} ({columnString}) VALUES ({placeHolderString})", valueTuple


def update(table):
    def newUpdate(cursor, data, key_dic):
        sql, valueTuple = updateBuilder(data, table, key_dic)
        cursor.execute(sql, valueTuple)
    return newUpdate


def updateBuilder(data, table, key_dic):
    fieldList = [
        f.name
        for f in dataclasses.fields(data)
        if getattr(data, f.name) is not None
    ]
    if not fieldList:
        raise ValueError("nothing to update")
    if not key_dic:
        raise ValueError("need at least one key")
    valueTuple = tuple([getattr(data, f) for f in fieldList]) + tuple(key_dic.values())

    updateList = [f"{fieldItem} = %s" for fieldItem in fieldList]
    updateString = ", ".join(updateList)

    keyList = [f"{keyColumn} = %s" for keyColumn in key_dic]
    whereString = " AND ".join(keyList)

    return f"UPDATE {table} SET {updateString} WHERE {whereString}", valueTuple


def delete(table):
    def newDelete(cursor, key_dic):  # key_dic is column: term
        sql, valueTuple = deleteBuilder(table, key_dic)
        cursor.execute(sql, valueTuple)
    return newDelete


def deleteBuilder(table, key_dic):  # key_dic is column: term
    if not key_dic:
        raise ValueError("need at least one key")
    keyList = [f"{keyColumn} = %s" for keyColumn in key_dic]
    whereString = " AND ".join(keyList)
    return f"DELETE FROM {table} WHERE {whereString}", tuple(key_dic.values())

def select(table): 
    def newSelect(cursor, key_dic, columns, conjunctions):  # key_dic is column: term
        sql, valueTuple = selectBuilder(table, columns, key_dic, conjunctions)
        cursor.execute(sql, valueTuple)
        return cursor.fetchall()
    return newSelect


<<<<<<< HEAD:crudFactory.py
def selectBuilder(table, columns, key_dic, conjunctions):
    if not columns:
        raise ValueError("need at least one column to select")

    columnString = ", ".join(columns)

    if not key_dic:
        return f"SELECT {columnString} FROM {table}", ()

    keyList = [f"{keyColumn} LIKE %s" for keyColumn in key_dic]
    valueTuple = tuple(f"%{key}%" for key in key_dic.values())

    if len(conjunctions) != len(keyList) - 1:
        raise ValueError("incorrect number of conjunctions")

    for conj in conjunctions:
        if conj not in ("AND", "OR"):
            raise ValueError("invalid conjunction")

    whereString = keyList[0]

    for i, conj in enumerate(conjunctions):
        whereString += f" {conj} {keyList[i + 1]}"

    return (
        f"SELECT {columnString} FROM {table} WHERE {whereString}",
        valueTuple
    )
=======
def selectBuilder(table, columns, key_dic, conjunctions): #key_dic is column: term
    columnString = ", ".join(columns) 
    valueTuple = tuple()
    sql = f"SELECT {columnString} FROM {table}"

    if key_dic:
        keyList = [f"{keyColumn} LIKE %s" for keyColumn in key_dic]
        whereString = ""

        if len(keyList) == len(conjunctions):
            conjunctions = conjunctions[0:-1]

        for i, conj in enumerate(conjunctions):
            whereString += f"{keyList[i]} {conj} "

        whereString += keyList[-1]
        sql = f"{sql} WHERE {whereString}"

        valueTuple = tuple([f"%{key}%" for key in key_dic.values()])
    return sql , valueTuple
>>>>>>> 45c3261b9dc1f734b3b798e39ae74c5b09ed29f4:operationHandlers/crudFactory.py
