import pymysql
from pymysql.constants import CLIENT
from operationHandlers import productOperationHandler, customerOperationHandler, discountOperationHandler, inventoryOperationHandler, rewardOperationHandler, staffOperationHandler, storeOperationHandler, storeTransactionHandler, salesOperationHandler
from parameterBuilders import TransactionparameterBuilder, crudParameterBuilder, customerParameterBuilder, rewardsParameterBuilder, salesParameterBuilder, inventoryParameterBuilder
from helpers.types import (
    Product, Staff, Store, Discount, Member, Customer
)
from helpers.functions import printTable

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
    5: 4,  # Inventory
    6: 6,  # Customers
    7: 3,  # Sales
    8: 2,  # Rewards
    9: 1,  # Transaction
}

parameterBuilders = {
    1: crudParameterBuilder,
    2: crudParameterBuilder,
    3: crudParameterBuilder,
    4: crudParameterBuilder,
    5: inventoryParameterBuilder,
    6: customerParameterBuilder,
    7: salesParameterBuilder,
    8: rewardsParameterBuilder,
    9: TransactionparameterBuilder,
}

operationHandlers = {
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


operationMap = {
    1: {  # Products
        1: {"function": "create", "input": "create", "type": Product},
        2: {"function": "update", "input": "update", "type": Product},
        3: {"function": "delete", "input": "delete", "type": Product},
        4: {"function": "select", "input": "read", "type": Product}
    },

    2: {  # Discounts
        1: {"function": "create", "input": "create", "type": Discount},
        2: {"function": "update", "input": "update", "type": Discount},
        3: {"function": "delete", "input": "delete", "type": Discount},
        4: {"function": "select", "input": "read", "type": Discount}
    },

    3: {  # Staff
        1: {"function": "create", "input": "create", "type": Staff},
        2: {"function": "update", "input": "update", "type": Staff},
        3: {"function": "delete", "input": "delete", "type": Staff},
        4: {"function": "select", "input": "read", "type": Staff}
    },

    4: {  # Stores
        1: {"function": "create", "input": "create", "type": Store},
        2: {"function": "update", "input": "update", "type": Store},
        3: {"function": "delete", "input": "delete", "type": Store},
        4: {"function": "select", "input": "read", "type": Store}
    },

    5: {  # Inventory
        1: {"function": "increaseInventory", "input": "inventoryChangeBuilder", "type": None},
        2: {"function": "decreaseInventory", "input": "inventoryChangeBuilder", "type": None},
        3: {"function": "searchInventoryByStore", "input": "inventoryByStoreBuilder", "type": None},
        4: {"function": "searchInventoryByProduct", "input": "inventoryByProductBuilder", "type": None}
    },

    6: {  # Customers
        1: {"function": "createCustomer", "input": "create", "type": Customer},
        2: {"function": "createMember", "input": "create", "type": Member},
        3: {"function": "update", "input": "update", "type": Member},
        4: {"function": "delete", "input": "delete", "type": Member},
        5: {"function": "select", "input": "read", "type": Member},
        6: {"function": "createCustomerReport", "input": "spendReportBuilder", "type": None},
    },

    7: {  # Sales
        1: {"function": "totalSales", "input": "salesParamBuilder"},
        2: {"function": "totalSales", "input": "salesParamBuilder"},
        3: {"function": "totalSales", "input": "salesParamBuilder"},
    },

    8: {  # Rewards
        1: {"function": "monthlyReward", "input": "customerReward"},
        2: {"function": "quarterlyReward", "input": "staffReward"},
    },

    9: {  # Transaction
        1: {"function": "recordTransaction", "input": "storeTransactionParamBuilder", "type": None}
    }
}

def homeMenu():
    with open("scripts/startupScript.md", "r", encoding="utf-8") as f:
        print(f.read())  # get text from the scripts folder
    while True: 
        try:
            answer = int(input()) # type check answer
            break
        except ValueError:
            print("\nplease type a number\n") 
            continue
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

    while True:
        newOperation = input()  # type check answer
        try:
            newOperation = int(newOperation)
            break
        except ValueError:
            print("\nplease type a number\n") 
            continue

    if newOperation > operationAmount[desiredOperation] or newOperation < 0:
        print(f"\nanswer must be within 1 and {operationAmount[desiredOperation]}\n")
        input("press enter to continue")
        newOperation = getOperation(
            desiredOperation
        )  # if answer was incorrect pick up from where the user left off

    return newOperation

def executeRequest(module, operationToExicute):

    operationData = operationMap.get(module).get(operationToExicute)

    builderModule = parameterBuilders[module]
    builder = getattr(builderModule, operationData["input"])

    dataType = operationData.get("type")
    if module == 7:
        parameters = builder(operationToExicute)
    elif dataType:
        parameters = builder(dataType())
    else: 
        parameters = builder()

    handlerModule = operationHandlers[module]
    handler = getattr(handlerModule, operationData["function"])
    output = handler(*parameters)
    if output is None:
        return
    if operationData["input"] == "read":
        printTable(parameters[0], output)   # parameters[0] is the columns list
    else:
        print(output)

def swagaholics():
    while True:
        module = (
            homeMenu()
        )  # returns answer as a int to be mapped to the dictionary
        if module == 0:
            print("\nHave a good day!!")
            break
        operationToExicute = getOperation(module)
        if operationToExicute == 0:
            continue
        executeRequest(module, operationToExicute)
        
        print("\nyour process has been exicuted")
        input("press enter to continue")
