from datetime import date

def storeTransactionParamBuilder():    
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
        quantity = int(input(f"Enter quantity of item {i + 1}: "))
        items.append((productID, quantity))

    return (
        transactionID,
        storeID,
        customerID,
        staffID,
        saleDate,
        items
    )