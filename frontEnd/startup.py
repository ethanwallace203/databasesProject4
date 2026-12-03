import pymysql
from pymysql.constants import CLIENT
<<<<<<< HEAD
import discountOperationHandler
import customerOperationHandler
import productOperationHandler
import salesOperationHandler
import staffOperationHandler
import storeOperationHandler
import rewardOperationHandler
import storeTransactionHandler
import inventoryOperationHandler
from crudparameterBuilder import create, read
=======
from operationHandlers import productOperationHandler, customerOperationHandler, discountOperationHandler, inventoryOperationHandler, rewardOperationHandler, salesOperationHandler, staffOperationHandler, storeOperationHandler, storeTransactionHandler, salesOperationHandler
from parameterBuilders.crudParameterBuilder import create, read, update, delete
>>>>>>> 45c3261b9dc1f734b3b798e39ae74c5b09ed29f4
from datetime import date
from helpers.types import (
    Product, Staff, Store, Discount, Member, Stock
)
<<<<<<< HEAD

=======
>>>>>>> 45c3261b9dc1f734b3b798e39ae74c5b09ed29f4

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

menuTypes = {
    1: Product,
    2: Discount,
    3: Staff,
    4: Store,
    5: Stock,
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
    6: 4,  # Customers
    7: 3,  # Sales
    8: 2,  # Rewards
    9: 1,  # Transaction
}

menuModules = {
    1: productOperationHandler,    # Manage Products
    2: discountOperationHandler,   # Manage Discounts
    3: staffOperationHandler,      # Manage Staff
    4: storeOperationHandler,      # Manage Stores
    5: inventoryOperationHandler,  # Manage Inventory
    6: customerOperationHandler,   # Manage Members
    7: salesOperationHandler,      # Manage Sales
    8: rewardOperationHandler,     # Manage Rewards
    9: storeTransactionHandler,    # Complete a Transaction
}

<<<<<<< HEAD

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

    5: {  # Inventory
        1: {"function": "create_inventory", "input": "create", "type": Stock},
        2: {"function": "update_inventory", "input": "update", "type": Stock},
        3: {"function": "delete_inventory", "input": "delete", "type": Stock},
        4: {"function": "select_inventory", "input": "read", "type": Stock},
        5: {"function": "increaseInventory", "input": "increase", "type": None}
    },

    6: {  # Customers
        1: {"function": "create_customer", "input": "create", "type": Member},
        2: {"function": "update_customer", "input": "update", "type": Member},
        3: {"function": "delete_customer", "input": "delete", "type": Member},
        4: {"function": "select_customer", "input": "read", "type": Member}
    },

    7: {  # Sales
        1: {"function": "create_sale", "input": "create", "type": None},
        2: {"function": "update_sale", "input": "update", "type": None},
        3: {"function": "select_sale", "input": "read", "type": None}
    },

    8: {  # Rewards
        1: {"function": "monthlyReward", "input": "monthly"},
        2: {"function": "quarterlyReward", "input": "quarterly"}
    },

    9: {  # Transaction
        1: {"function": "recordTransaction", "input": "transaction", "type": None}
    }
}

=======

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

    5: {  # Inventory
        1: {"function": "create_inventory", "input": "create", "type": Stock},
        2: {"function": "update_inventory", "input": "update", "type": Stock},
        3: {"function": "delete_inventory", "input": "delete", "type": Stock},
        4: {"function": "select_inventory", "input": "read", "type": Stock},
        5: {"function": "increaseInventory", "input": "increase", "type": None}
    },

    6: {  # Customers
        1: {"function": "create_customer", "input": "create", "type": Member},
        2: {"function": "update_customer", "input": "update", "type": Member},
        3: {"function": "delete_customer", "input": "delete", "type": Member},
        4: {"function": "select_customer", "input": "read", "type": Member},
        5: {"function": "select_customer", "input": "calculate", "type": Member},
    },

    7: {  # Sales
        1: {"function": "create_sale", "input": "create", "type": None},
        2: {"function": "update_sale", "input": "update", "type": None},
        3: {"function": "select_sale", "input": "read", "type": None}
    },

    8: {  # Rewards
        1: {"function": "monthlyReward", "input": "monthly"},
        2: {"function": "quarterlyReward", "input": "quarterly"}
    },

    9: {  # Transaction
        1: {"function": "recordTransaction", "input": "transaction", "type": None}
    }
}
>>>>>>> 45c3261b9dc1f734b3b798e39ae74c5b09ed29f4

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

def runOperation(desiredOperation, specificOperationAnswer):

    operation = operationMap.get(desiredOperation, {}).get(specificOperationAnswer)

    if operation is None:
        print("This operation has not been implemented yet.")
        return

    module = menuModules[desiredOperation]
    action = getattr(module, operation["function"])
    inputType = operation["input"]
<<<<<<< HEAD

    if inputType == "create":
        fields = create(operation["type"]())
        results = action(fields)

    elif inputType == "update":
        fields = create(operation["type"]())
        key_dic, columns, conjunction = read(operation["type"]())
        results = action(fields, key_dic)

    elif inputType == "delete":
        key_dic, columns, conjunction = read(operation["type"]())
        results = action(key_dic)

    elif inputType == "read":
        key_dic, columns, conjunction = read(operation["type"]())
        results = action(key_dic, columns, conjunction)

    elif inputType == "monthly":
        year = int(input("Enter year: "))
        month = int(input("Enter month (1-12): "))
        results = action(year, month)

    elif inputType == "quarterly":
        year = int(input("Enter year: "))
        quarter = int(input("Enter quarter (1-4): "))
        results = action(year, quarter)

    elif inputType == "increase":
        storeID = int(input("Enter store ID: "))
        productID = int(input("Enter product ID: "))
        amount = int(input("Enter quantity to add: "))
        results = action(storeID, productID, amount)

    elif inputType == "transaction":
        transactionID = int(input("Enter transaction ID: "))
        storeID = int(input("Enter store ID: "))
        customerID = int(input("Enter customer ID: "))
        staffID = int(input("Enter staff ID: "))

        saleDate = date.fromisoformat(
            input("Enter sale date (YYYY-MM-DD): ")
        )

        items = []
        itemCount = int(input("How many different products are being purchased? "))

        for i in range(itemCount):
            productID = int(input(f"Enter product ID for item {i + 1}: "))
            quantity = int(input(f"Enter quantity for item {i + 1}: "))
            items.append((productID, quantity))

        results = action(
            transactionID,
            storeID,
            customerID,
            staffID,
            saleDate,
            items
        )

    else:
        print("Unknown input type.")
        return

    if results is not None:
        if isinstance(results, (list, tuple)):
            for row in results:
                print(row)
        else:
            print(results)


while True:

    desiredOperation = homeMenu()

    if desiredOperation == 0:
        print("\nHave a good day!!")
        break

    specificOperationAnswer = getOperation(desiredOperation)

    if specificOperationAnswer == 0:
        continue

    runOperation(desiredOperation, specificOperationAnswer)
=======






    elif inputType == "transaction":
        

    else:
        print("Unknown input type.")
        return

    if results is not None:
        if isinstance(results, (list, tuple)):
            for row in results:
                print(row)
        else:
            print(results)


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
        runOperation(desiredOperation, specificOperationAnswer)
>>>>>>> 45c3261b9dc1f734b3b798e39ae74c5b09ed29f4
