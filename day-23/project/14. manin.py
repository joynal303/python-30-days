#Step 1: Project Setup
"""project/
│
├── main.py
└── petcare.db"""

#Database Connection
import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

print("Database Connected Successfully!")

#Step 2: Create Pets Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    species TEXT
)
""")

connection.commit()

print("Pets Table Created Successfully!")

#Step 3: Add Pet (INSERT)

name = input("Enter Pet Name: ")
age = int(input("Enter Pet Age: "))
species = input("Enter Pet Species: ")

cursor.execute(
    "INSERT INTO pets (name, age, species) VALUES (?, ?, ?)",
    (name, age, species)
)

connection.commit()

name = input("Enter Pet Name: ")
age = int(input("Enter Pet Age: "))
species = input("Enter Pet Species: ")

cursor.execute(
    "INSERT INTO pets (name, age, species) VALUES (?, ?, ?)",
    (name, age, species)
)

connection.commit()

print("Pet Added Successfully!")

#Step 4: View All Pets (SELECT)
cursor.execute("SELECT * FROM pets")
pets = cursor.fetchall()

for pet in pets:
    print(f"ID: {pet[0]}")
    print(f"Name: {pet[1]}")
    print(f"Age: {pet[2]}")
    print(f"Species: {pet[3]}")
    print("-" * 25)

#Step 5: Search Pet (SELECT + WHERE)
search_name = input("Enter Pet Name to Search: ")

cursor.execute(
    "SELECT * FROM pets WHERE name = ?",
    (search_name,)
)

pet = cursor.fetchone()

if pet:
    print("Pet Found!")
    print(f"ID: {pet[0]}")
    print(f"Name: {pet[1]}")
    print(f"Age: {pet[2]}")
    print(f"Species: {pet[3]}")
else:
    print("Pet Not Found!")

#Step 6: Update Pet, Rocky-এর বয়স ২ থেকে ৩ বছর করতে হবে।

update_name = input("Enter Pet Name to Update: ")
new_age = int(input("Enter New Age: "))

cursor.execute(
    "UPDATE pets SET age = ? WHERE name = ?",
    (new_age, update_name)
)

connection.commit()

if cursor.rowcount > 0:
    print("Pet Updated Successfully!")
else:
    print("Pet Not Found!")

#Step 7: Delete, কোনো Pet-এর নাম দিয়ে Database থেকে তার Record মুছে ফেলব।

delete_name = input("Enter Pet Name to Delete: ")

cursor.execute(
    "DELETE FROM pets WHERE name = ?",
    (delete_name,)
)

connection.commit()

if cursor.rowcount > 0:
    print("Pet Deleted Successfully!")
else:
    print("Pet Not Found!")

"""নতুন বিষয়
- DELETE FROM pets → Pet-এর Record মুছে ফেলবে।
- WHERE name = ? → নির্দিষ্ট Pet নির্বাচন করবে।
- rowcount → কতটি Record Delete হয়েছে জানাবে।"""

#Step 8: Close Database Connection, সব কাজ শেষ হলে Database Connection বন্ধ করতে হবে।
connection.close()
print("Database Connection Closed!")

"""কাজ শেষে Database Connection বন্ধ করলে System-এর Resource সঠিকভাবে মুক্ত হয়।"""












"""ন আমাদের Project-এর সবচেয়ে গুরুত্বপূর্ণ ধাপ: Interactive Menu System তৈরি করা।
এখন পর্যন্ত প্রতিটি Feature আলাদাভাবে Run হয়েছে। এবার এমনভাবে তৈরি করব যেন User Menu 
থেকে নিজের পছন্দমতো কাজ করতে পারে।"""

#Step 9: Create Main Menu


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
    name = input("Enter Pet Name: ")
    age = int(input("Enter Pet Age: "))
    species = input("Enter Pet Species: ")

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
