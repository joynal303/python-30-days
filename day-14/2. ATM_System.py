#Level 1 — Beginner
"""Requirements
1. শুরুতে Account Balance থাকবে 10000 টাকা।
2. User একটি Option নির্বাচন করবে।
3. তিনটি Option থাকবে:
   - 1 — Check Balance
   - 2 — Deposit Money
   - 3 — Withdraw Money
   - 4 — Exit
4. Deposit করলে Balance বৃদ্ধি পাবে।
5. Withdraw করলে Balance কমবে।
6. Balance-এর চেয়ে বেশি টাকা Withdraw করতে পারবে না।
7. Negative বা Zero Amount গ্রহণ করা যাবে না।
8. ভুল Option দিলে Invalid Choice দেখাবে।"""


balance = 10000

while True:
    print("\n===== Welcome to ATM =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        print(f"Your Current Balance: {balance} BDT")
    elif choice == "2":
        amount = int(input("Enter Deposit Amount: "))
        if amount > 0:
            balance += amount
            print("Deposit Successful!")
            print(f"Your New Balance: {balance} BDT")
        else:
            print("Invalid Amount!")
    elif choice == "3":
        amount = int(input("Enter Withdraw Amount: "))
        if amount <= 0:
            print("Invalid Amount!")
        elif amount > balance:
            print("Insufficient Balance!")
        else:
            balance -= amount
            print("Withdraw Successful!")
            print(f"Your New Balance: {balance} BDT")
    elif choice == "4":
        print("Thank You for Using ATM!")
        break
    else:
        print("Invalid Choice!")
