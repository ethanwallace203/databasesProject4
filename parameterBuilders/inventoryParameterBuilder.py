def inventoryChangeBuilder():   
    storeID = int(input("Enter store ID: "))
    productID = int(input("Enter product ID: "))
    amount = int(input("Enter amount: "))
    return storeID, productID, amount


def inventoryByStoreBuilder():            
    storeID = int(input("Enter store ID: "))
    productID = int(input("Enter product ID: "))
    return (storeID, productID)


def inventoryByProductBuilder(): 
    productID = int(input("Enter product ID: "))
    return (productID,)