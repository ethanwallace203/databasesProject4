import pymysql
from pymysql.constants import CLIENT
from operationHandlers import customerOperationHandler, discountOperationHandler, inventoryOperationHandler, rewardOperationHandler, salesOperationHandler, staffOperationHandler, storeOperationHandler, storeTransactionHandler, salesOperationHandler



conn = pymysql.connect(
    host="localhost", user="root", passwd="root", client_flag=CLIENT.MULTI_STATEMENTS
)

with conn:
    with conn.cursor() as cursor:
        print("Creating Database and Tables")
        with open("frontEnd/startup.sql", "r") as f:
            sql = f.read()
        cursor.execute(sql)
        while cursor.nextset():
            pass
        print("inserting data into tables")
        with open("frontEnd/seedData.sql", "r") as f:
            sql = f.read()
        cursor.execute(sql)
        while cursor.nextset():
            pass
    conn.commit()

managementSelection = {
    1: "Products",
    2: "Discounts",
    3: "Staff",
    4: "Stores",
    5: "Inventory",
    6: "Customers",
    7: "Sales",
    8: "Rewards",
    9: "Transaction",
    0: "Exit",
}

paths = {
    1: "scripts/standardManagementScript.md",  # Products
    2: "scripts/standardManagementScript.md",  # Discounts
    3: "scripts/standardManagementScript.md",  # Staff
    4: "scripts/standardManagementScript.md",  # Stores
    5: "scripts/inventoryScript.md",  # Inventory
    6: "scripts/customersScript.md",  # Customers
    7: "scripts/salesScript.md",  # Sales
    8: "scripts/rewardScript.md",  # Rewards
    9: "scripts/TransactionScript.md",  # Transaction
}


operationAmount = {
    1: 4,  # Products
    2: 4,  # Discounts
    3: 4,  # Staff
    4: 4,  # Stores
    5: 5,  # Inventory
    6: 5,  # Customers
    7: 3,  # Sales
    8: 2,  # Rewards
    9: 0,  # Transaction
}

crudSelect = {
    1: "create",
    2: "read",
    3: "update",
    4: "delete",
}

crudinputSelector = {
    1: "create",
    2: "read",
    3: "update",
    4: "delete",
}


def homeMenu():
    with open("scripts/startupScript.md", "r", encoding="utf-8") as f:
        print(f.read())  # get text from the scripts folder

    answer = int(input())  # type check answer

    if 0 > answer or answer > 9:
        print("\nanswer must be within 0 and 9\n")
        input("press enter to continue")
        answer = (
            homeMenu()
        )  # if answer was incorrect pick up from where the user left off

    return answer


def getOperation(desiredOperation):
    path = f"{paths[desiredOperation]}"

    with open(path, "r", encoding="utf-8") as f:
        text = (
            f.read()
        )  # get text from the scripts folder to insert the name of the desired operation

    formated = text.format(
        name=managementSelection[desiredOperation]
    )  # insert the desired operation name into the md
    print(formated)

    newOperation = int(input())  # type check answer

    if newOperation > operationAmount[desiredOperation] or newOperation < 0:
        print("\nanswer must be within 1 and 4\n")
        input("press enter to continue")
        newOperation = getOperation(
            desiredOperation
        )  # if answer was incorrect pick up from where the user left off

    return newOperation

def runManageSales():
    with open("scripts/salesScript.md") as salesScript:
        print(salesScript)

def runScript(table, operation):
    table + operation

def swagaholics():
    while True:
        desiredOperation = (
            homeMenu()
        )  # returns answer as a int to be mapped to the dictionary
        if desiredOperation == 0:
            print("\nHave a good day!!")
            break
        specificOperationAnswer = getOperation(desiredOperation)
        if specificOperationAnswer == 0:
            continue
        if desiredOperation < 5:
            getattr(menuModules, crudSelect[specificOperationAnswer])()
