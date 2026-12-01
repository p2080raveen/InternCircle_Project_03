
import csv
from datetime import datetime

# CSV file name
FILE = "expenses.csv"

# Column names
FIELDS = ["date", "category", "description", "amount"]


def create_file():
    try:
        with open(FILE, "x", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()

    except FileExistsError:
        pass



def save_expense(expense):
    with open(FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)

    print("Expense saved successfully!")



def load_expenses():
    try:
        with open(FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


def add_expense():

    print("\n--- Add New Expense ---")

    # Get and validate date
    while True:
        date = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    # Get category
    category = input("Enter category: ").strip()

    if category == "":
        print("Category cannot be empty!")
        return

    # Get description
    description = input("Enter description: ").strip()

    # Get and validate amount
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid amount.")

    # Store expense
    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(expense)



def view_expenses():

    expenses = load_expenses()

    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    print("-" * 65)
    print(f"{'Date':<12}{'Category':<15}{'Description':<23}{'Amount':>10}")
    print("-" * 65)

    for expense in expenses:
        print(
            f"{expense['date']:<12}"
            f"{expense['category']:<15}"
            f"{expense['description']:<23}"
            f"{float(expense['amount']):>10.2f}"
        )

    print("-" * 65)



def filter_expenses():

    expenses = load_expenses()

    if not expenses:
        print("No expenses available to filter.")
        return

    print("\n--- Filter Expenses ---")
    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format! Use YYYY-MM.")
            return

        filtered = [
            expense for expense in expenses
            if expense["date"].startswith(month)
        ]

    else:
        print("Invalid choice!")
        return

    if not filtered:
        print("No matching expenses found.")
    else:
        print("\n--- Filtered Expenses ---")

        for expense in filtered:
            print(
                expense["date"],
                "|", expense["category"],
                "|", expense["description"],
                "|", expense["amount"]
            )



def show_summary():

    expenses = load_expenses()

    if not expenses:
        print("No expenses available for summary.")
        return

    category_totals = {}

    grand_total = 0
    biggest_expense = 0

    for expense in expenses:

        category = expense["category"]
        amount = float(expense["amount"])

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

        grand_total += amount

        if amount > biggest_expense:
            biggest_expense = amount

    print("\n--- Expense Summary ---")

    for category, total in category_totals.items():
        print(f"{category}: ₹{total:.2f}")

    print("-----------------------")
    print(f"Grand Total: ₹{grand_total:.2f}")
    print(f"Biggest Expense: ₹{biggest_expense:.2f}")



def main():

    create_file()

    while True:

        print("\n==============================")
        print("     PERSONAL EXPENSE TRACKER")
        print("==============================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()
