import re
from datetime import date
from pathlib import Path

SALES_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "salesScript.md"

def salesParamBuilder(option):
    while True:
        try:
            store_id = int(input("Enter the store ID: ").strip())
            if store_id > 0:
                break
        except ValueError:
            pass
        print("Enter a positive whole number for the store ID.")

    prompt, pattern, suffix = {
        1: ("Enter a date (YYYY-MM-DD): ", r"[0-9]{4}-[0-9]{2}-[0-9]{2}", ""),
        2: ("Enter a month (YYYY-MM): ", r"[0-9]{4}-[0-9]{2}", "-01"),
        3: ("Enter a year (YYYY): ", r"[0-9]{4}", "-01-01"),
    }[option]

    while True:
        value = input(prompt).strip()

        if re.fullmatch(pattern, value):
            try:
                selected_date = date.fromisoformat(value + suffix)
                break
            except ValueError:
                pass
        print("Enter a valid value in the format shown.")
    return (option, store_id, selected_date)