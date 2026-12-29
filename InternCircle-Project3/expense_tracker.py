
import csv
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]

print("Personal Expense Tracker")


# Save expense into CSV file
def save_expense(row):
    try:
        open(FILE).close()
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, FIELDS)
            writer.writeheader()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, FIELDS)
        writer.writerow(row)


# Add new expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))
        if amount < 0:
            print("Amount cannot be negative!")
            return
    except ValueError:
        print("Please enter a valid number!")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(expense)
    print("Expense added successfully!")


# View all expenses
def view_expenses():
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            print("\n--- All Expenses ---")
            found = False

            for row in reader:
                print(
                    row["date"],
                    row["category"],
                    row["description"],
                    row["amount"]
                )
                found = True

            if not found:
                print("No expenses found!")

    except FileNotFoundError:
        print("No expenses found!")


# Filter expenses by category
def filter_expenses():
    category = input("Enter category to filter: ").strip().lower()

    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            print("\n--- Filtered Expenses ---")
            found = False

            for row in reader:
                if row["category"].strip().lower() == category:
                    print(
                        row["date"],
                        row["category"],
                        row["description"],
                        row["amount"]
                    )
                    found = True

            if not found:
                print("No expenses found in this category.")

    except FileNotFoundError:
        print("No expenses found!")


# Filter expenses by month
def filter_by_month():
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month! Use YYYY-MM.")
        return

    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            print("\n--- Monthly Expenses ---")
            found = False

            for row in reader:
                if row["date"].startswith(month):
                    print(
                        row["date"],
                        row["category"],
                        row["description"],
                        row["amount"]
                    )
                    found = True

            if not found:
                print("No expenses found for this month.")

    except FileNotFoundError:
        print("No expenses found!")



# Expense Summary
def expense_summary():
    category_totals = defaultdict(float)
    total_expense = 0
    biggest_expense = None

    try:
        with open(FILE, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                amount = float(row["amount"])
                category = row["category"]

                category_totals[category] += amount
                total_expense += amount

                if biggest_expense is None or amount > biggest_expense["amount"]:
                    biggest_expense = {
                        "description": row["description"],
                        "amount": amount
                    }

        print("\n--- Expense Summary ---")

        for category, amount in category_totals.items():
            print(f"{category}: Rs. {amount:.2f}")

        print(f"\nTotal Expense: Rs. {total_expense:.2f}")

        if biggest_expense:
            print(
                f"Biggest Expense: {biggest_expense['description']} "
                f"- Rs. {biggest_expense['amount']:.2f}"
            )
        else:
            print("No expenses found!")

    except FileNotFoundError:
        print("No expenses found!")


# Main Menu
def main():
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            print("\n1. Filter by Category")
            print("2. Filter by Month")

            filter_choice = input("Choose filter (1-2): ")

            if filter_choice == "1":
                filter_expenses()
            elif filter_choice == "2":
                filter_by_month()
            else:
                print("Invalid filter choice!")

        elif choice == "4":
            expense_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


# Start the program
if __name__ == "__main__":
    main()


