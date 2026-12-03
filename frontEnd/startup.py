import pymysql
from pymysql.constants import CLIENT
import discountOperationHandler
import customerOperationHandler
import productOperationHandler
import salesOperationHandler
import staffOperationHandler
import storeOperationHandler
import rewardOperationHandler
from crudparameterBuilder import create, read
from helpers.types import (
    Product, Staff, Store, Discount, Member
)


conn = pymysql.connect(
    host="localhost", user="root", passwd="root", client_flag=CLIENT.MULTI_STATEMENTS
)

with conn:
    with conn.cursor() as cursor:
        print("Creating Database and Tables")
        with open("startup/startup.sql", "r") as f:
            sql = f.read()
        cursor.execute(sql)
        while cursor.nextset():
            pass
        print("inserting data into tables")
        with open("startup/seedData.sql", "r") as f:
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

menuTypes = {
    1: Product,
    2: Discount,
    3: Staff,
    4: Store,
    6: Member,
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

menuModules = {
    1: productOperationHandler,    # Manage Products
    2: discountOperationHandler,   # Manage Discounts
    3: staffOperationHandler,      # Manage Staff
    4: storeOperationHandler,      # Manage Stores
    5: None,                       # Manage Inventory
    6: customerOperationHandler,   # Manage Members
    7: salesOperationHandler,      # Manage Sales
    8: rewardOperationHandler,     # Manage Rewards
    9: None,                       # Complete a Transaction
    0: None,                       # Exit
}


operationMap = {
    1: {  # Products
        1: {"function": "create_product", "input": "create", "type": Product},
        2: {"function": "update_product", "input": "update", "type": Product},
        3: {"function": "delete_product", "input": "delete", "type": Product},
        4: {"function": "select_product", "input": "read", "type": Product}
    },

    2: {  # Discounts
        1: {"function": "create_discount", "input": "create", "type": Discount},
        2: {"function": "update_discount", "input": "update", "type": Discount},
        3: {"function": "delete_discount", "input": "delete", "type": Discount},
        4: {"function": "select_discount", "input": "read", "type": Discount}
    },

    3: {  # Staff
        1: {"function": "create_staff", "input": "create", "type": Staff},
        2: {"function": "update_staff", "input": "update", "type": Staff},
        3: {"function": "delete_staff", "input": "delete", "type": Staff},
        4: {"function": "select_staff", "input": "read", "type": Staff}
    },

    4: {  # Stores
        1: {"function": "create_store", "input": "create", "type": Store},
        2: {"function": "update_store", "input": "update", "type": Store},
        3: {"function": "delete_store", "input": "delete", "type": Store},
        4: {"function": "select_store", "input": "read", "type": Store}
    },

    6: {  # Customers
        1: {"function": "create_customer", "input": "create", "type": Member},
        2: {"function": "update_customer", "input": "update", "type": Member},
        3: {"function": "delete_customer", "input": "delete", "type": Member},
        4: {"function": "select_customer", "input": "read", "type": Member}
    },

    8: {  # Rewards
        1: {"function": "monthlyReward", "input": "monthly"},
        2: {"function": "quarterlyReward", "input": "quarterly"}
    }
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


def runOperation(desiredOperation, specificOperationAnswer):

    operation = operationMap.get(desiredOperation, {}).get(specificOperationAnswer)

    if operation is None:
        print("This operation has not been implemented yet.")
        return

    module = menuModules[desiredOperation]

    action = getattr(module, operation["function"])

    inputType = operation["input"]

    # Create
    if inputType == "create":
        fields = create(operation["type"]())
        results = action(fields)

    # Update
    elif inputType == "update":
        fields = create(operation["type"]())
        key_dic, columns, conjunction = read(operation["type"]())
        results = action(fields, key_dic)

    # Delete
    elif inputType == "delete":
        key_dic, columns, conjunction = read(operation["type"]())
        results = action(key_dic)

    # Read
    elif inputType == "read":
        key_dic, columns, conjunction = read(operation["type"]())
        results = action(key_dic, columns, conjunction)

    # Monthly rewards
    elif inputType == "monthly":
        year = int(input("Enter year: "))
        month = int(input("Enter month (1-12): "))
        results = action(year, month)

    # Quarterly rewards
    elif inputType == "quarterly":
        year = int(input("Enter year: "))
        quarter = int(input("Enter quarter (1-4): "))
        results = action(year, quarter)

    else:
        print("Unknown input type.")
        return

    if results is not None:
        for row in results:
            print(row)


while True:

    desiredOperation = homeMenu()

    if desiredOperation == 0:
        print("\nHave a good day!!")
        break

    specificOperationAnswer = getOperation(desiredOperation)

    if specificOperationAnswer == 0:
        continue

    runOperation(desiredOperation, specificOperationAnswer)