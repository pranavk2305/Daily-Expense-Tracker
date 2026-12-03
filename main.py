import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
THRESHOLD = 5000.0

VALID_CATEGORIES = [
    "Food",
    "Transport",
    "Education",
    "Shopping",
    "Other"
]

expenses = []


# Load expenses from CSV
def load_expenses():
    expenses.clear()

    if not os.path.exists(FILE_NAME):
        return

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                amount = float(row["amount"])
                datetime.strptime(row["date"], "%d-%m-%Y")

                if amount <= 0 or not row["category"]:
                    continue

                expenses.append({
                    "category": row["category"],
                    "amount": amount,
                    "date": row["date"]
                })

    except (ValueError, KeyError, OSError, TypeError):
        print("Warning: Could not read some expense data.")


# Save expenses to CSV
def save_expenses():
    try:
        with open(FILE_NAME, "w", newline="") as file:
            fieldnames = ["category", "amount", "date"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(expenses)

    except OSError:
        print("Error: Unable to save expenses.")


# Add a new expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    category = input(
        "Enter category (Food/Transport/Education/Shopping/Other): "
    ).strip().title()

    if category not in VALID_CATEGORIES:
        print("Invalid category. Please choose a valid category.")
        return

    try:
        amount = float(input("Enter amount (₹): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        date_input = input("Enter date (DD-MM-YYYY): ").strip()
        date = datetime.strptime(
            date_input, "%d-%m-%Y"
        ).strftime("%d-%m-%Y")

        expense = {
            "category": category,
            "amount": amount,
            "date": date
        }

        expenses.append(expense)
        save_expenses()

        print("\nExpense added successfully!")

        if amount > THRESHOLD:
            print("Warning: This single expense exceeds the threshold!")

    except ValueError:
        print("Invalid amount or date. Please try again.")


# Display all expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")

    if not expenses:
        print("No expenses recorded.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['date']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']:.2f}"
        )


# Category-wise summary
def category_summary():
    print("\n===== CATEGORY SUMMARY =====")

    if not expenses:
        print("No expenses available.")
        return

    categories = {}

    for expense in expenses:
        category = expense["category"]
        categories[category] = (
            categories.get(category, 0) + expense["amount"]
        )

    for category, total in sorted(categories.items()):
        print(f"{category}: ₹{total:.2f}")


# Check spending threshold
def check_threshold():
    print("\n===== THRESHOLD CHECK =====")

    total = sum(expense["amount"] for expense in expenses)

    print(f"Spending Threshold: ₹{THRESHOLD:.2f}")
    print(f"Current Total: ₹{total:.2f}")

    if total > THRESHOLD:
        print("Status: Threshold exceeded!")
    else:
        print(f"Remaining Budget: ₹{THRESHOLD - total:.2f}")


# Expense analysis
def expense_analysis():
    print("\n===== EXPENSE ANALYSIS =====")

    if not expenses:
        print("No expenses available for analysis.")
        return

    total = sum(expense["amount"] for expense in expenses)
    count = len(expenses)
    average = total / count

    highest = max(expenses, key=lambda item: item["amount"])
    lowest = min(expenses, key=lambda item: item["amount"])

    print(f"Total Expenses: ₹{total:.2f}")
    print(f"Number of Expenses: {count}")
    print(f"Average Expense: ₹{average:.2f}")
    print(
        f"Highest Expense: ₹{highest['amount']:.2f} "
        f"({highest['category']})"
    )
    print(
        f"Lowest Expense: ₹{lowest['amount']:.2f} "
        f"({lowest['category']})"
    )

    category_summary()


# Main menu
def main():
    load_expenses()

    while True:
        print("\n================================")
        print("       DAILY EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Check Spending Threshold")
        print("5. View Expense Analysis")
        print("6. Exit")
        print("================================")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_expense()

            elif choice == 2:
                view_expenses()

            elif choice == 3:
                category_summary()

            elif choice == 4:
                check_threshold()

            elif choice == 5:
                expense_analysis()

            elif choice == 6:
                save_expenses()
                print("Thank you for using Daily Expense Tracker!")
                break

            else:
                print("Invalid choice. Enter a number between 1 and 6.")

        except ValueError:
            print("Please enter a valid menu number.")


if __name__ == "__main__":
    main()
