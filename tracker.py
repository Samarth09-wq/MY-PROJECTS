import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    item = input("Enter expense description: ")
    try:
        amount = float(input("Enter amount: "))
        expenses.append({"item": item, "amount": amount})
        save_expenses(expenses)
        print("Expense added!\n")
    except ValueError:
        print("Invalid amount. Please enter a number.\n")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    print("\n--- Your Expenses ---")
    total = 0
    for idx, exp in enumerate(expenses, start=1):
        print(f"{idx}. {exp['item']} - ₹{exp['amount']:.2f}")
        total += exp["amount"]
    print(f"Total: ₹{total:.2f}\n")

def main():
    expenses = load_expenses()
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
