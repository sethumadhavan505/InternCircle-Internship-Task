"""CSV-backed personal expense tracker."""
import csv
from pathlib import Path
from datetime import date

CSV_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]


def ensure_file():
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def load_expenses():
    ensure_file()
    with CSV_FILE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def add_expense():
    category = input("Category: ").strip().title()
    description = input("Description: ").strip()
    if not category or not description:
        print("Category and description are required.")
        return
    while True:
        try:
            amount = float(input("Amount (INR): ").strip())
            if amount <= 0:
                raise ValueError
            break
        except ValueError:
            print("Enter a valid amount greater than zero.")
    expense = {"date": date.today().isoformat(), "category": category,
               "description": description, "amount": f"{amount:.2f}"}
    ensure_file()
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        csv.DictWriter(file, fieldnames=FIELDS).writerow(expense)
    print("Expense saved.")


def show_expenses(category_filter=None):
    rows = load_expenses()
    if category_filter:
        rows = [row for row in rows if row["category"].lower() == category_filter.lower()]
    if not rows:
        print("No expenses found.")
        return
    print(f"\n{'Date':12} {'Category':16} {'Amount (INR)':>13}  Description")
    print("-" * 65)
    for row in rows:
        print(f"{row['date']:12} {row['category']:16} {float(row['amount']):13.2f}  {row['description']}")


def show_summary():
    totals = {}
    for row in load_expenses():
        totals[row["category"]] = totals.get(row["category"], 0) + float(row["amount"])
    if not totals:
        print("No expenses to summarise.")
        return
    print("\nCategory summary:")
    for category, total in sorted(totals.items()):
        print(f"{category}: INR {total:.2f}")
    print(f"Total: INR {sum(totals.values()):.2f}")


def main():
    ensure_file()
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add expense  2. View all  3. Filter by category  4. Summary  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_expenses(input("Category to filter: ").strip())
        elif choice == "4":
            show_summary()
        elif choice == "5":
            break
        else:
            print("Choose an option from 1 to 5.")


if __name__ == "__main__":
    main()
