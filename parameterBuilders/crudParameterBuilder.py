import dataclasses, re
from helpers.rules import rules
from helpers.functions import boolChoice
from decimal import InvalidOperation


conjunctionSelection = {
    1: "AND",
    2: "OR",
    0: None,     # "no", no more filters
}

def create(data):
    fieldList = [f.name for f in dataclasses.fields(data)]
    for field in fieldList:
        askField(data, field)
    return (data, )

def read(data):
    fieldList = [f.name for f in dataclasses.fields(data)]
    key_dic = {}
    conjunctions = []
    columns = []
    done = False
    while True:
        rest = [f for f in fieldList if f not in columns]
        print("*, " + ", ".join(rest))
        if len(columns) < len(fieldList):
            selectColumn = input("\nwhich column(s) do you wish to see\n").strip()
            if selectColumn == "*":
                columns = list(fieldList)
                break
            if selectColumn not in fieldList:
                print("not a valid column")
                continue
            if selectColumn in columns:
                if boolChoice("This column has already been selected do you wish to remove it?"):
                    columns.remove(selectColumn)
                continue
            columns.append(selectColumn)
            if boolChoice("do you want to add another column to view?"):
                continue
            if not columns:
                print("must specify at least one column to view")
                continue
        break
    while True:
        if key_dic:
            print(f"your filters so far {[key_dic]}")
        print(fieldList)
        whereColumn = input("\ntype which column you wish to filter for exactly:\n").strip()
        if whereColumn == "":
            if boolChoice("are you sure you do not want to use a filter"):
                break
            continue
        if whereColumn not in fieldList:
            print("not a column")
            continue
        filterTerm = input(f"\ntype the term you wish to filer on {whereColumn} exactly:\n").strip()
        key_dic[whereColumn] = filterTerm

        with open("scripts/conjuctionScript.md", "r", encoding="utf-8") as f:
                print(f.read())
        while True:
            conj = input()
            if conj == "0": 
                done = True
                break
            if conj in ("1", "2"):
                conjunctions.append(conjunctionSelection[int(conj)])
                break
            else:
                print("invalid choice")
                continue
        if done:
            break
    return (columns, key_dic, conjunctions)

def update(data):
    fieldList = [f.name for f in dataclasses.fields(data)]
    updatedList = []
    key_dic = {}
    while True:
        print(" ".join(fieldList))
        field = input("\nwhat field do you wish to update\n").strip()
        if field not in fieldList:
            print("not a valid field")
            continue
        if field in updatedList:
            if not boolChoice("do you wish to over write your previous update"):
                continue
        if not askField(data, field):
            print("you must specify at least one field to update")
            continue
        updatedList.append(field)
        if boolChoice("want to change another field"):
            continue
        break
    while True:
        if key_dic:
            print(f"your filters so far {[key_dic]}")
        print(fieldList)
        whereColumn = input("\ntype which column you wish to filter for exactly:\n").strip()
        if whereColumn == "":
            print("you must specifiy a filter")
            continue
        if whereColumn not in fieldList:
            print("not a column")
            continue
        if whereColumn in updatedList:
            print("that column is being updated, pick another to filter on")
            continue
        filterTerm = input(f"type the term you wish to filer on {whereColumn} exactly:").strip()
        key_dic[whereColumn] = filterTerm
        if boolChoice("want to add another filter?"):
            continue
        break
    return (data, key_dic)

def delete(data):
    fieldList = [f.name for f in dataclasses.fields(data)]
    key_dic = {}
    while True:
        if key_dic:
            print(f"your filters so far {[key_dic]}")
        print(fieldList)
        whereColumn = input("\ntype which column you wish to filter for exactly:\n").strip()
        if whereColumn == "":
            print("must specify the filter")
            continue
        if whereColumn not in fieldList:
            print("not a column")
            continue
        filterTerm = input(f"\ntype the term you wish to filer on {whereColumn} exactly:\n").strip()
        key_dic[whereColumn] = filterTerm
        if boolChoice("want to add another filter?"):
            continue
        if not boolChoice("are you sure you want to do this?"):
            return None
        if not boolChoice("like sure, sure"):
            return None
        if not boolChoice("once you do this it can not be undone"):
            return None
        if not boolChoice("last chance"):
            return None

        break
    return (key_dic,)

def askField(data, field):
    required = ""
    pattern = ""
    maxLen = ""
    fieldRules = rules.get(type(data).__name__, {}).get(field, {})
    if fieldRules.get("required"):
        required += " This field is required"
    if "pattern" in fieldRules:
        pattern = f" it must follow this pattern {fieldRules.get("pattern")}"
    if "maxLen" in fieldRules:
        maxLen = f" max length of {fieldRules.get("maxLen")}"
    while True:
        text = input(f"\ninput {field} exactly{pattern}{maxLen}{required}\n")
        if text == "":
            if fieldRules.get("required"):
                print("\nthis field is required\n")
                continue
            else:
                return False
        if "maxLen" in fieldRules:
            if len(text) > fieldRules.get("maxLen"):
                print("\nentry was to long\n")
                continue
        if "pattern" in fieldRules:
            if  not re.fullmatch(fieldRules["pattern"], text):
                print("\nInput did not match the pattern\n")
                continue
        try:
            text = fieldRules.get("type", str)(text)
        except ValueError:
            print("Incorrect field type")
            continue
        except InvalidOperation:
            print("this field must be a double")
            continue
        if "min" in fieldRules and text < fieldRules["min"]:
            print("value to small")
            continue
        if "max" in fieldRules and text > fieldRules["max"]:
            print("value too large")
            continue
        setattr(data, field, text)
        return True
