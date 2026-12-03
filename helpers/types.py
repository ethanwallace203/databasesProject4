from dataclasses import dataclass
import datetime
from decimal import Decimal


@dataclass
class Customer:
    customerID: int | None = None


@dataclass
class Member:
    customerID: int | None = None
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    activeStatus: bool | None = None
    address: str | None = None
    rewardsPoints: int | None = None


@dataclass
class Store:
    storeID: int | None = None
    address: str | None = None
    phone: str | None = None


@dataclass
class Staff:
    staffID: int | None = None
    name: str | None = None
    address: str | None = None
    email: str | None = None
    phone: str | None = None
    age: int | None = None
    hireDate: datetime.date | None = None
    jobTitle: str | None = None


@dataclass
class Product:
    productID: int | None = None
    productName: str | None = None
    buyPrice: Decimal | None = None
    sellPrice: Decimal | None = None


@dataclass
class Transaction:
    transactionID: int | None = None
    customerID: int | None = None
    staffID: int | None = None
    storeID: int | None = None
    date: datetime.date | None = None
    totalAmount: Decimal | None = None


@dataclass
class TransactionItem:
    transactionID: int | None = None
    productID: int | None = None
    quantity: int | None = None


@dataclass
class Discount:
    productID: int | None = None
    discountInfo: str | None = None
    dateValidity: datetime.date | None = None


@dataclass
class Stock:
    storeID: int | None = None
    productID: int | None = None
    quantity: int | None = None


@dataclass
class SignUp:
    customerID: int | None = None
    staffID: int | None = None
    storeID: int | None = None
    dateOfSignUp: datetime.date | None = None

