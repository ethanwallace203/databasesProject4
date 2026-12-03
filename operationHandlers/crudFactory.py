import dataclasses


def crudInsert(table):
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


def crudUpdate(table):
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


def crudDelete(table):
    def newDelete(cursor, key_dic): #key_dic is column: term
        sql, valueTuple = deleteBuilder(table, key_dic)
        cursor.execute(sql, valueTuple)
    return newDelete


def deleteBuilder(table, key_dic): #key_dic is column: term
    if not key_dic:
        raise ValueError("need at least one key")
    keyList = [f"{keyColumn} = %s" for keyColumn in key_dic]
    whereString = " AND ".join(keyList)
    return f"DELETE FROM {table} WHERE {whereString}", tuple(key_dic.values())

def crudSelect(table): 
    def newSelect(cursor, key_dic, columns, conjunctions): #key_dic is column: term
        sql, valueTuple = selectBuilder(table, columns, key_dic, conjunctions)
        cursor.execute(sql, valueTuple)
        return cursor.fetchall()
    return newSelect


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