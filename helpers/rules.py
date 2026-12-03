from datetime import date
from decimal import Decimal

toDate = date.fromisoformat

def toBool(text):
    value = text.strip().lower()
    if value in ("yes", "y", "true", "1"):
        return True
    if value in ("no", "n", "false", "0"):
        return False
    raise ValueError("expected yes or no")


def toDate(text):
    return date.fromisoformat(text.strip())   # expects YYYY-MM-DD


phonePattern = r"\d{3}-\d{3}-\d{4}"

rules = {
    "Customer": {
        "customerID": {"type": int, "required": True, "unique": True},
    },
    "Member": {
        "customerID":    {"type": int, "required": True, "unique": True, "fk": ("Customer", "customerID")},
        "name":          {"type": str, "required": True, "maxLen": 50},
        "email":         {"type": str, "maxLen": 25, "unique": True},
        "phone":         {"type": str, "maxLen": 12, "pattern": phonePattern},
        "activeStatus":  {"type": toBool},
        "address":       {"type": str, "maxLen": 40},
        "rewardsPoints": {"type": int, "min": 0},
    },
    "Store": {
        "storeID": {"type": int, "required": True, "unique": True},
        "address": {"type": str, "maxLen": 40},
        "phone":   {"type": str, "maxLen": 12, "pattern": phonePattern},
    },
    "Staff": {
        "staffID":  {"type": int, "required": True, "unique": True},
        "name":     {"type": str, "required": True, "maxLen": 50},
        "address":  {"type": str, "maxLen": 40},
        "email":    {"type": str, "maxLen": 25},
        "phone":    {"type": str, "maxLen": 12, "pattern": phonePattern},
        "age":      {"type": int, "min": 0},
        "hireDate": {"type": toDate},
        "jobTitle": {"type": str, "maxLen": 25},
    },
    "Product": {
        "productID":   {"type": int, "required": True, "unique": True},
        "productName": {"type": str, "required": True, "maxLen": 50},
        "buyPrice":    {"type": Decimal, "required": True, "min": 0},
        "sellPrice":   {"type": Decimal, "required": True, "min": 0},
    },
    "Transaction": {
        "transactionID": {"type": int, "required": True, "unique": True},
        "customerID":    {"type": int, "required": True, "fk": ("Customer", "customerID")},
        "staffID":       {"type": int, "required": True, "fk": ("Staff", "staffID")},
        "storeID":       {"type": int, "required": True, "fk": ("Store", "storeID")},
        "date":          {"type": toDate},
        "totalAmount":   {"type": Decimal, "required": True, "min": 0},
    },
    "TransactionItem": {
        "transactionID": {"type": int, "required": True, "fk": ("Transaction", "transactionID")},
        "productID":     {"type": int, "required": True, "fk": ("Product", "productID")},
        "quantity":      {"type": int, "min": 1},
    },
    "Discount": {
        "productID":    {"type": int, "required": True, "unique": True, "fk": ("Product", "productID")},
        "discountInfo": {"type": str, "required": True, "maxLen": 100},
        "dateValidity": {"type": toDate, "required": True},
    },
    "Stock": {
        "storeID":   {"type": int, "required": True, "fk": ("Store", "storeID")},
        "productID": {"type": int, "required": True, "fk": ("Product", "productID")},
        "quantity":  {"type": int, "min": 0},
    },
    "SignUp": {
        "customerID":   {"type": int, "required": True, "unique": True, "fk": ("Member", "customerID")},
        "staffID":      {"type": int, "required": True, "fk": ("Staff", "staffID")},
        "storeID":      {"type": int, "required": True, "fk": ("Store", "storeID")},
        "dateOfSignUp": {"type": toDate, "required": True},
    },
}