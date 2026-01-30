import csv
from datetime import datetime

FILE = "expenses.csv"

def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category (food/travel/etc): ")
    note = input("Enter note: ")
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, amount, category, note])

    print("✅ Expense added\n")


def view_expenses():
    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            total = 0
            print("\n--- All Expenses ---")
            for row in reader:
                print(row)
                total += float(row[1])

        print("Total Spent:", total, "\n")
    except FileNotFoundError:
        print("No expenses found\n")


def category_total():
    cat = input("Enter category to filter: ")
    total = 0

    try:
        with open(FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[2] == cat:
                    total += float(row[1])

        print(f"Total for {cat}:", total, "\n")
    except FileNotFoundError:
        print("No data found\n")


while True:
    print("=== Expense Tracker ===")
    print("1. Add Expense")
    print("2. View All")
    print("3. Category Total")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        category_total()
    elif choice == "4":
        break
    else:
        print("Invalid choice\n")
