
expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Enter amount: "))
        expenses.append({"name": name, "amount": amount})
        print("Expense added successfully!")

    elif choice == "2":
        for expense in expenses:
            print(expense["name"], expense["amount"])

    elif choice == "3":
        total = sum(e["amount"] for e in expenses)
        print("Total expenses:", total)

    elif choice == "4":
        break

    else:
        print("Invalid choice")
