#Delete Pet Enhancement
"""আমরা এতে যোগ করব:
1. Pet ID Validation
2. Pet Exists Check
3. Delete করার আগে Pet Information Display
4. Yes/No Confirmation
5. Successful Deletion Message"""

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

    # Duplicate Pet Check
    cursor.execute(
        "SELECT id FROM pets WHERE TRIM(name) = ? COLLATE NOCASE",
        (name,)
    )
    existing_pet = cursor.fetchone()

    if existing_pet is not None:
        print("Pet Already Exists!")
        return

    # Insert New Pet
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
    search_name = input("Enter Pet Name to Search: ").strip()

    if not search_name:
        print("Pet Name cannot be empty!")
        return

    cursor.execute(
    "SELECT * FROM pets WHERE LOWER(name) LIKE LOWER(?)",
    (f"%{search_name}%",)
    )
    pets = cursor.fetchall()

    if pets:
        print("\nPet Found!")
        for pet in pets:
            print(f"ID: {pet[0]}")
            print(f"Name: {pet[1]}")
            print(f"Age: {pet[2]}")
            print(f"Species: {pet[3]}")
            print("-" * 25)
    else:
        print("Pet Not Found!")



#update_pet by ID
def update_pet():
    while True:
        try:
            pet_id = int(input("Enter Pet ID to Update: "))
            if pet_id <= 0:
                print("Pet ID must be greater than 0!")
            else:
                break
        except ValueError:
            print("Invalid Input! Please Enter a Number.")

    # Check Pet Exists
    cursor.execute(
        "SELECT * FROM pets WHERE id = ?",
        (pet_id,)
    )
    pet = cursor.fetchone()

    if not pet:
        print("Pet Not Found!")
        return

    print("\nCurrent Pet Information:")
    print(f"ID: {pet[0]}")
    print(f"Name: {pet[1]}")
    print(f"Age: {pet[2]}")
    print(f"Species: {pet[3]}")

    # Get New Age
    while True:
        try:
            new_age = int(input("Enter New Age: "))
            if new_age < 0:
                print("Age cannot be negative!")
            else:
                break
        except ValueError:
            print("Invalid Input! Please Enter a Number.")

    # Confirmation
    confirm = input("Are you sure you want to update this pet? (yes/no): ").strip().lower()

    if confirm != "yes":
        print("Update Cancelled!")
        return

    # Update Pet
    cursor.execute(
        "UPDATE pets SET age = ? WHERE id = ?",
        (new_age, pet_id)
    )
    connection.commit()

    print("Pet Updated Successfully!")

    """নতুন যা শিখলে
        - pet_id <= 0 → ভুল ID আটকায়।
        - new_age < 0 → Negative Age আটকায়।
        - try-except → ভুল Input দিলে Program বন্ধ হয় না।
        - cursor.rowcount → কতটি Row পরিবর্তন হয়েছে তা জানায়।"""



# Delete Pet
def delete_pet():
    while True:
        try:
            pet_id = int(input("Enter Pet ID to Delete: "))
            if pet_id <= 0:
                print("Pet ID must be greater than 0!")
            else:
                break
        except ValueError:
            print("Invalid Input! Please Enter a Number.")

    # Check Pet Exists
    cursor.execute(
        "SELECT * FROM pets WHERE id = ?",
        (pet_id,)
    )
    pet = cursor.fetchone()

    if not pet:
        print("Pet Not Found!")
        return

    # Display Pet Information
    print("\nPet Information:")
    print(f"ID: {pet[0]}")
    print(f"Name: {pet[1]}")
    print(f"Age: {pet[2]}")
    print(f"Species: {pet[3]}")

    # Delete Confirmation
    confirm = input(
        "Are you sure you want to delete this pet? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Delete Cancelled!")
        return

    # Delete Pet
    cursor.execute(
        "DELETE FROM pets WHERE id = ?",
        (pet_id,)
    )
    connection.commit()

    if cursor.rowcount > 0:
        print("Pet Deleted Successfully!")
    else:
        print("Pet Not Found!")

    """নতুন বিষয়
    - SELECT → Delete করার আগে Pet খুঁজে বের করে।
    - fetchone() → একটি Pet-এর তথ্য নেয়।
    - confirm → ব্যবহারকারীর অনুমতি নেয়।
    - DELETE → নির্দিষ্ট ID-এর Pet মুছে দেয়।
    - commit() → Database-এ পরিবর্তন স্থায়ী করে।"""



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
