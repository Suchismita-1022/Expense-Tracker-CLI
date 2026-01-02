import argparse
import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def generate_id(expenses):
    return max([e["id"] for e in expenses], default=0) + 1


def add_expense(description, amount, category):
    if amount <= 0:
        print("Amount must be greater than 0.")
        return

    expenses = load_data()
    expense = {
        "id": generate_id(expenses),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_data(expenses)
    print(f"Expense added successfully (ID: {expense['id']})")


def list_expenses():
    expenses = load_data()
    if not expenses:
        print("No expenses found.")
        return

    print("ID  Date        Description     Amount   Category")
    for e in expenses:
        print(f"{e['id']}   {e['date']}  {e['description']:<15} ${e['amount']}   {e['category']}")


def delete_expense(expense_id):
    expenses = load_data()
    updated = [e for e in expenses if e["id"] != expense_id]

    if len(expenses) == len(updated):
        print("Expense ID not found.")
        return

    save_data(updated)
    print("Expense deleted successfully")


def update_expense(expense_id, description, amount, category):
    expenses = load_data()
    for e in expenses:
        if e["id"] == expense_id:
            if description:
                e["description"] = description
            if amount:
                e["amount"] = amount
            if category:
                e["category"] = category

            save_data(expenses)
            print("Expense updated successfully")
            return

    print("Expense ID not found.")


def summary(month=None):
    expenses = load_data()
    total = 0
    current_year = datetime.now().year

    for e in expenses:
        date = datetime.strptime(e["date"], "%Y-%m-%d")
        if month and (date.month != month or date.year != current_year):
            continue
        total += e["amount"]

    if month:
        print(f"Total expenses for month {month}: ${total}")
    else:
        print(f"Total expenses: ${total}")


def export_csv():
    import csv

    expenses = load_data()
    filename = "expenses.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["id", "date", "description", "amount", "category"]
        )
        writer.writeheader()
        writer.writerows(expenses)

    print(f"Expenses exported to {filename}")


def main():
    parser = argparse.ArgumentParser(description="Expense Tracker CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Add
    add = subparsers.add_parser("add")
    add.add_argument("--description", required=True)
    add.add_argument("--amount", type=float, required=True)
    add.add_argument("--category", default="General")

    # List
    subparsers.add_parser("list")

    # Delete
    delete = subparsers.add_parser("delete")
    delete.add_argument("--id", type=int, required=True)

    # Update
    update = subparsers.add_parser("update")
    update.add_argument("--id", type=int, required=True)
    update.add_argument("--description")
    update.add_argument("--amount", type=float)
    update.add_argument("--category")

    # Summary
    summary_cmd = subparsers.add_parser("summary")
    summary_cmd.add_argument("--month", type=int)

    # Export
    subparsers.add_parser("export")

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.description, args.amount, args.category)

    elif args.command == "list":
        list_expenses()

    elif args.command == "delete":
        delete_expense(args.id)

    elif args.command == "update":
        update_expense(args.id, args.description, args.amount, args.category)

    elif args.command == "summary":
        summary(args.month)

    elif args.command == "export":
        export_csv()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
