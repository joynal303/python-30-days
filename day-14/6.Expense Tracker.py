
expenses = []

def add_expense():
    category = input("Enter Expense Category: ")
    amount = float(input("Enter Expense Amount: "))

    if amount <= 0:
        print("Invalid Amount!")
    else:
        expense = {
            "category": category,
            "amount": amount
        }
        expenses.append(expense)
        print("Expense Added Successfully!")

def view_expenses():
    if len(expenses) == 0:
        print("No Expenses Found!")
    else:
        print("\n===== Expense History =====")
        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. {expense['category']} - {expense['amount']} BDT")
def show_summary():
    if len(expenses) == 0:
        print("No Expenses Found!")
    else:
        total = sum(expense["amount"] for expense in expenses)
        count = len(expenses)
        average = total / count
        print("\n===== Expense Summary =====")
        print(f"Total Expenses: {total:.2f} BDT")
        print(f"Number of Expenses: {count}")
        print(f"Average Expense: {average:.2f} BDT")

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Summary")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        show_summary()
    elif choice == "4":
        print("Thank You for Using Expense Tracker!")
        break
    else:
        print("Invalid Choice!")
