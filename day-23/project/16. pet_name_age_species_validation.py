#Step 11: Pet Age Validation

"""এখন add_pet() Function-এ বয়সের জায়গায় কেউ 
abc, -5 বা অন্য ভুল Input দিলে Program যেন Crash না করে।"""

#প্রথমে এই অংশটি:age = int(input("Enter Pet Age: "))

#পরিবর্তন করে লেখো:
"""while True:
    try:
        age = int(input("Enter Pet Age: "))

        if age < 0:
            print("Age cannot be negative!")
        else:
            break

    except ValueError:
        print("Invalid Input! Please Enter a Number.")
"""
"""while True:
    try:
        age = int(input("Enter Pet Age: "))

        if age < 0:
            print("Age cannot be negative!")
        else:
            break

    except ValueError:
        print("Invalid Input! Please Enter a Number.")while True:
    try:
        age = int(input("Enter Pet Age: "))

        if age < 0:
            print("Age cannot be negative!")
        else:
            break

    except ValueError:
        print("Invalid Input! Please Enter a Number.")"""



import sqlite3

# Database Connection
connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    species TEXT
)
""")
connection.commit()


# Add Pet
def add_pet():
    while True:
        name = input("Enter Pet Name: ").strip()

        if name:
            break
        else:
            print("Pet Name cannot be empty!")
    """নতুন বিষয়:
        - .strip() → নামের শুরু ও শেষের অতিরিক্ত Space সরিয়ে দেয়।
        - if name: → নাম খালি কি না পরীক্ষা করে।
        - break → সঠিক নাম পেলে Loop বন্ধ করে।"""
    while True:
        try:
            age = int(input("Enter Pet Age: "))

            if age < 0:
                print("Age cannot be negative!")
            else:
                break
        except ValueError:
            print("Invalid Input! Please Enter a Number.")

    while True:
        species = input("Enter Pet Species: ").strip()

        if species:
            break
        else:
            print("Pet Species cannot be empty!")

            """এখানে .strip() দিয়ে অতিরিক্ত Space সরানো হচ্ছে 
            এবং if species: দিয়ে খালি Input আটকানো হচ্ছে।"""

    cursor.execute(
        "INSERT INTO pets (name, age, species) VALUES (?, ?, ?)",
        (name, age, species)
    )
    connection.commit()
    print("Pet Added Successfully!")


# View All Pets
def view_pets():
    cursor.execute("SELECT * FROM pets")
    pets = cursor.fetchall()

    if pets:
        for pet in pets:
            print(f"\nID: {pet[0]}")
            print(f"Name: {pet[1]}")
            print(f"Age: {pet[2]}")
            print(f"Species: {pet[3]}")
            print("-" * 25)
    else:
        print("No Pets Found!")


# Search Pet
def search_pet():
    search_name = input("Enter Pet Name to Search: ")

    cursor.execute(
        "SELECT * FROM pets WHERE name = ?",
        (search_name,)
    )
    pet = cursor.fetchone()

    if pet:
        print("\nPet Found!")
        print(f"ID: {pet[0]}")
        print(f"Name: {pet[1]}")
        print(f"Age: {pet[2]}")
        print(f"Species: {pet[3]}")
    else:
        print("Pet Not Found!")


# Update Pet
def update_pet():
    pet_id = int(input("Enter Pet ID to Update: "))
    new_age = int(input("Enter New Age: "))

    cursor.execute(
        "UPDATE pets SET age = ? WHERE id = ?",
        (new_age, pet_id)
    )
    connection.commit()

    if cursor.rowcount > 0:
        print("Pet Updated Successfully!")
    else:
        print("Pet Not Found!")


# Delete Pet
def delete_pet():
    pet_id = int(input("Enter Pet ID to Delete: "))

    cursor.execute(
        "DELETE FROM pets WHERE id = ?",
        (pet_id,)
    )
    connection.commit()

    if cursor.rowcount > 0:
        print("Pet Deleted Successfully!")
    else:
        print("Pet Not Found!")


# Main Menu
try:
    while True:
        print("\n===== PET MANAGEMENT SYSTEM =====")
        print("1. Add Pet")
        print("2. View All Pets")
        print("3. Search Pet")
        print("4. Update Pet")
        print("5. Delete Pet")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_pet()
        elif choice == "2":
            view_pets()
        elif choice == "3":
            search_pet()
        elif choice == "4":
            update_pet()
        elif choice == "5":
            delete_pet()
        elif choice == "6":
            print("Thank You for Using Pet Management System!")
            break
        else:
            print("Invalid Choice! Try Again.")

except ValueError:
    print("Invalid Input! Please Enter Correct Data.")

finally:
    connection.close()
    print("Database Connection Closed!")
