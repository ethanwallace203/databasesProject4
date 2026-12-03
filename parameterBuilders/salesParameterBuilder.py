import dataclasses, re
from datetime import date
from helpers.rules import rules, converters
from pathlib import Path

SALES_SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "salesScript.md"

def read():
    menu = SALES_SCRIPT.read_text(encoding="utf-8").rstrip()

    while True:
        choice = input(menu + " ").strip()

        if choice == "0":
            return None

        if choice in ("1", "2", "3"):
            option = int(choice)
            break

        print("Invalid choice. Enter 1, 2, 3, or 0 to go back.\n")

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
    return option, store_id, selected_date