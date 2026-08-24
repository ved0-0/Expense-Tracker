"""A simple command-line personal expense tracker.

Expenses are saved automatically in expenses.json in the same folder as this
program. The project uses only Python's standard library.
"""

import json
from datetime import datetime
from pathlib import Path


DATA_FILE = Path(__file__).with_name("expenses.json")


def load_expenses():
    """Return saved expenses, or an empty list when no data exists yet."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            expenses = json.load(file)
        return expenses if isinstance(expenses, list) else []
    except (json.JSONDecodeError, OSError):
        print("Could not read saved expenses. Starting with an empty list.")
        return []


def save_expenses(expenses):
    """Save all expenses to the JSON data file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def get_next_id(expenses):
    """Create a simple ID that is one greater than the current largest ID."""
    if not expenses:
        return 1
    return max(expense["id"] for expense in expenses) + 1


def get_amount():
    """Ask for a positive amount and keep asking until it is valid."""
    while True:
        try:
            amount = float(input("Amount (Rs.): ").strip())
            if amount > 0:
                return round(amount, 2)
            print("Please enter an amount greater than 0.")
        except ValueError:
            print("Please enter a valid number, for example 250 or 99.50.")


def get_date():
    """Ask for a date in YYYY-MM-DD, with today's date as the default."""
    today = datetime.today().strftime("%Y-%m-%d")
    while True:
        date = input(f"Date [{today}]: ").strip() or today
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Use the format YYYY-MM-DD, for example 2026-08-24.")


def add_expense(expenses):
    """Collect expense details and save the new expense."""
    print("\n--- Add Expense ---")
    category = input("Category: ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    expense = {
        "id": get_next_id(expenses),
        "amount": get_amount(),
        "category": category.title(),
        "description": input("Description: ").strip(),
        "date": get_date(),
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added and saved.")


def view_expenses(expenses):
    """Print all expenses in a readable table."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    print(f"{'ID':<5}{'Date':<12}{'Category':<16}{'Amount':>12}  Description")
    print("-" * 68)
    for expense in sorted(expenses, key=lambda item: (item["date"], item["id"]), reverse=True):
        print(
            f"{expense['id']:<5}{expense['date']:<12}{expense['category']:<16}"
            f"Rs. {expense['amount']:>8.2f}  {expense['description']}"
        )


def delete_expense(expenses):
    """Delete one expense selected by its ID."""
    if not expenses:
        print("\nNo expenses available to delete.")
        return

    view_expenses(expenses)
    try:
        expense_id = int(input("\nEnter the ID to delete (or 0 to cancel): ").strip())
    except ValueError:
        print("Please enter a whole-number ID.")
        return

    if expense_id == 0:
        print("Delete cancelled.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expense deleted.")
            return
    print("No expense found with that ID.")


def show_summary(expenses):
    """Show total spending and totals grouped by category."""
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    total = sum(expense["amount"] for expense in expenses)
    category_totals = {}
    for expense in expenses:
        category = expense["category"]
        category_totals[category] = category_totals.get(category, 0) + expense["amount"]

    print("\n--- Expense Summary ---")
    print(f"Total spending: Rs. {total:.2f}\n")
    print("By category:")
    for category in sorted(category_totals):
        print(f"{category:<16} Rs. {category_totals[category]:.2f}")


def show_menu():
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Delete expense")
    print("4. Show summary")
    print("5. Exit")


def main():
    expenses = load_expenses()

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expense(expenses)
        elif choice == "4":
            show_summary(expenses)
        elif choice == "5":
            print("Your expenses have been saved. Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
