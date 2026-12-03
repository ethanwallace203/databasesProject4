from parameterBuilders.crudParameterBuilder import create, update, read, delete
from datetime import date

def spendReportBuilder():
    while True:
        try:
            clientID = int(input("Enter client ID: "))
            break
        except ValueError:
            print("\nplease type a number\n")
    while True:
        start = askDate("Start date")
        end = askDate("End date")
        if end >= start:
            return (clientID, start, end)
        print("\nend date must not be before the start date\n")

def askDate(prompt):
    while True:
        try:
            return date.fromisoformat(input(prompt + " (YYYY-MM-DD): ").strip())
        except ValueError:
            print("\nuse the format YYYY-MM-DD\n")