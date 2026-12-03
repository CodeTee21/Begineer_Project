
import json

expenses = []

try:
    file = open("expense.json", "r")
    expenses = json.load(file)
    file.close()
except:
    expenses = []


def save_expenses():
    file = open("expense.json", "w")
    json.dump(expenses, file, indent=1)
    file.close()


while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Spending")
    print("5. Spending by Category")
    print("6. Exit")

    try:
        option = int(input("Choose an option: "))
    except:
        print("Invalid option, Please enter a number.")
        continue

    if option == 1:
        print("Add Expense")

        try:
            amount = float(input("Enter expense amount: "))
        except:
            print("Invalid amount.")
            continue

        category = input("Enter expense category: ").strip()
        description = input("Enter expense description: ").strip()

        expense = {
            "amount": amount,
            "category": category,
            "description": description
        }

        expenses.append(expense)
        save_expenses()

    elif option == 2:
        print("View Expenses")

        for i, expense in enumerate(expenses, start=1):
            print(f"\nExpense {i}")
            print("Amount:", expense["amount"])
            print("Category:", expense["category"])
            print("Description:", expense["description"])

    elif option == 3:
        print("Delete Expense")

        try:
            index_delete = int(input("Which expense do you want to delete? "))
        except:
            print("Invalid expense number.")
            continue

        if index_delete >= 1 and index_delete <= len(expenses):
            index_delete = index_delete - 1
            expenses.pop(index_delete)
            save_expenses()
            print("Expense deleted successfully.")
        else:
            print("Invalid expense number.")

    elif option == 4:
        print("Total Spending")

        total = 0
        for expense in expenses:
            total = total + expense["amount"]

        print(f"Total: {total}")

    elif option == 5:
        print("Spending by Category")

        category = input("Enter category: ")
        total = 0

        for expense in expenses:
            if expense["category"] == category:
                total = total + expense["amount"]

        print(f"{category} Total: {total}")

    elif option == 6:
        print("Exit")
        break

    else:
        print("Invalid input, try a number.")
