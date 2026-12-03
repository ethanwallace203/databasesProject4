def stockParameterBuilder():
    storeID = int(input("Enter store ID: "))
    productID = int(input("Enter product ID: "))
    amount = int(input("Enter quantity to add: "))
    return (storeID, productID, amount)