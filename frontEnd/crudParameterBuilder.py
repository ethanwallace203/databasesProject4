import dataclasses
import re
from helpers.rules import rules, converters


def create(data):
    fieldList = [f.name for f in dataclasses.fields(data)]
    for field in fieldList:
        required = ""
        pattern = ""
        maxLen = ""
        while True:
            fieldRules = rules.get(type(data).__name__).get(field, {})
            if fieldRules.get("required"):
                required += " This field is required"
            if "pattern" in fieldRules:
                pattern = f"it must follow this pattern {fieldRules.get('pattern')}"
            if "maxLen" in fieldRules:
                maxLen = f"max length of {fieldRules.get('maxLen')}"
            text = input(f"input {field} exactly {pattern} {maxLen} {required}")

            if text == "":
                if fieldRules.get("required"):
                    print("\nthis field is required\n")
                    continue
                else:
                    break
            if "maxLen" in fieldRules:
                if len(text) > fieldRules.get("maxLen"):
                    print("\nentry was to long\n")
                    continue
            if "pattern" in fieldRules:
                if  not re.fullmatch(fieldRules["pattern"], text):
                    print("\nInput did not match the pattern\n")
                    continue
            try:
                typeName = fieldRules.get("type", str)
                realType = converters[typeName]
                text = realType(text)
            except ValueError:
                print("Incorrect field type")
                continue
            setattr(data, field, text)
            break
    return data


conjunctionSelection = {
    1: "AND",
    2: "OR",
    0: None,     # "no", no more filters
}

def read(data):
    fieldList = [f.name for f in dataclasses.fields(data)]
    key_dic = {}
    conjunction = []
    columns = []
    while True:
        print("*" + fieldList)
        if columns:
            whereColumn = input("which column(s) do you wish to see").strip()
            columns.append(whereColumn)
        else:
            whereColumn = input("which column(s) do you wish to see").strip()
        break
    while True:
        print(fieldList)
        whereColumn = input("type which column you wish to filter for exactly:").strip()

        if whereColumn == "":
            break
        if whereColumn not in fieldList:
            print("not a column")
        filterTerm = input(f"type the term you wish to filer on {whereColumn} exactly:").strip()
        key_dic[whereColumn] = filterTerm

        with open("scripts/conjuctionScript.md", "r", encoding="utf-8") as f:
            print(f.read())
        conj = input()
        if conj == 0: 
            break
        else:
            conjunction.append(conjunctionSelection[conj])

def update(data):
    pass
    
def delete(data):
    pass