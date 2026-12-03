from helpers.functions import connect
from datetime import date as Date, timedelta

def totalSales(args, storeID, date):
    option = int(args)
    choices = ["day","month","year"]

    if option == 0:
        return None
    
    if option <= len(choices):
        choice = choices[option - 1]
    else:
        raise ValueError("Enter a valid value according to the choices.")

    selected = Date.fromisoformat(date) if isinstance(date, str) else date
    match choice: 
        case "day":
            start = selected
            end = start + timedelta(days = 1)
        case "month":
            start = selected.replace(day=1)
            end = (start + timedelta(days=32)).replace(day=1)
        case "year":
            start = Date(selected.year, 1, 1)
            end = Date(selected.year + 1, 1, 1)
    sql = """
        SELECT COALESCE(SUM(totalAmount), 0) AS total_sales
        FROM `Transaction`
        WHERE storeID = %s AND `date` >= %s AND `date` < %s
    """
    conn = connect()
    with conn:
        with conn.cursor() as cursor:
            cursor.execute(sql, (storeID, start, end))
            return cursor.fetchone()
