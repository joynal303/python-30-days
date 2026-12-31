#Project Code Refactoring
"""এবার আমরা পুরো Project-এর Code আরও সুন্দর ও Professional করব।
শিখব:
1. Functions আলাদা করা।
2. Database connection management উন্নত করা।
3. Main Menu পরিষ্কার করা।
4. Error Handling উন্নত করা।
5. Code readability বাড়ানো।"""

"""প্রথমে তোমার কোডে ৪টি বিষয় উন্নত করব
1. print_pet() নামে একটি নতুন Function তৈরি করব, যাতে Pet Information বারবার লেখার প্রয়োজন না হয়।
2. Database Connection আলাদা Function-এ রাখব।
3. Main Menu আলাদা Function-এ রাখব।
4. try-except-finally দিয়ে Error Handling উন্নত করব।"""

#Duplicate Code কমানো
"""কোডে Pet Information Display করার একই অংশ তিন জায়গায় আছে:
- view_pets()
- update_pet()
- delete_pet()
এগুলো একটি Function দিয়ে পরিচালনা করা যায়।"""


"""def print_pet(pet):
    print(f"\nID: {pet[0]}")
    print(f"Name: {pet[1]}")
    print(f"Age: {pet[2]}")
    print(f"Species: {pet[3]}")
    print("-" * 25)"""
#Database Connection আলাদা করা
#আমরা এটিকে একটি Function-এর মধ্যে রাখব।


"""def connect_database():
    connection = sqlite3.connect("petcare.db")
    cursor = connection.cursor()
    return connection, cursor"""
#এখন আগের Connection Code-এর পরিবর্তে লিখবে:
#connection, cursor = connect_database()
"""বুঝে নাও
- connect_database() → Database-এর সঙ্গে Connection তৈরি করে।
- return connection, cursor → দুটি জিনিস ফেরত দেয়।
- connection, cursor = ... → দুটি Variable-এ গ্রহণ করে।"""

#Main Menu Refactoring
"""বর্তমানে তোমার Main Menu সরাসরি try ব্লকের মধ্যে আছে।

আমরা এটিকে main() Function-এর মধ্যে রাখব।"""


"""def main():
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
            print("Invalid Choice! Try Again.")"""
#এরপর আগের Main Menu-এর জায়গায় লিখবে:

"""try:
    main()
except ValueError:
    print("Invalid Input! Please Enter Correct Data.")
finally:
    connection.close()
    print("Database Connection Closed!")"""


"""নতুন বিষয়: main()
Python Project-এ main() Function ব্যবহার করলে Program কোথা থেকে শুরু হচ্ছে তা সহজে বোঝা যায়।"""


#Global Variable বুঝে ব্যবহার করা
#connection এবং cursor এখন Function-এর বাইরে তৈরি হচ্ছে:
#connection, cursor = connect_database()

"""এগুলোকে অন্য Function থেকে ব্যবহার করছ। Python-এ এগুলোকে Global Variables বলা হয়।

তবে Professional Project-এ আমরা ধীরে ধীরে Global Variable-এর ওপর নির্ভরতা কমাব এবং Database Connection-কে আরও ভালোভাবে পরিচালনা করব।"""

#Error Handling উন্নত করব।

"""except sqlite3.Error as error:
    print(f"Database Error: {error}")
except Exception as error:
    print(f"Unexpected Error: {error}")
finally:
    connection.close()
    print("Database Connection Closed!")"""


import sqlite3

# Database Connection
def connect_database():
    connection = sqlite3.connect("petcare.db")
    cursor = connection.cursor()
    return connection, cursor


connection, cursor = connect_database()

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


# Display Pet Information
def print_pet(pet):
    print(f"\nID: {pet[0]}")
    print(f"Name: {pet[1]}")
    print(f"Age: {pet[2]}")
    print(f"Species: {pet[3]}")
    print("-" * 25)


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
        print("\n===== ALL PETS =====")
        for pet in pets:
            print_pet(pet)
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
            print_pet(pet)
    else:
        print("Pet Not Found!")


# Update Pet by ID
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
    print_pet(pet)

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

    # Update Confirmation
    confirm = input(
        "Are you sure you want to update this pet? (yes/no): "
    ).strip().lower()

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
    print_pet(pet)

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


# Main Menu
def main():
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


# Program Execution
try:
    main()
except sqlite3.Error as error:
    print(f"Database Error: {error}")
except Exception as error:
    print(f"Unexpected Error: {error}")
finally:
    connection.close()
    print("Database Connection Closed!")
