#Database তৈরি
"""import sqlite3

connection = sqlite3.connect("petcare.db")
print("Database Connected Successfully!")
connection.close()"""

#Database Table তৈরি
"""Database-এর মধ্যে তথ্য রাখার জন্য Table ব্যবহার করা হয়।

ধরো, PetCare System-এ একটি pets Table থাকবে।
pets Table
id	name	age	species
1	Rocky	2	Dog
2	Mimi	1	Cat
3	Pigeon	3	Bird
প্রতিটি Row একটি Pet-এর তথ্য এবং প্রতিটি Column একটি নির্দিষ্ট তথ্যের ধরন।"""

import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    species TEXT
)
""")

connection.commit()
connection.close()

print("Pets Table Created Successfully!")

#Database-এ Data Insert করা, এবার আমাদের pets Table-এ নতুন Pet-এর তথ্য যোগ করব।
import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute("""
INSERT INTO pets (name, age, species)
VALUES (?, ?, ?)
""", ("Rocky", 2, "Dog"))

connection.commit()
connection.close()

print("Pet Added Successfully!")

"""কীভাবে কাজ করছে?
১. INSERT INTO
Table-এ নতুন Data যোগ করে।
২. VALUES (?, ?, ?)
এখানে ? হলো Parameter Placeholder।
৩. ("Rocky", 2, "Dog")
এই তিনটি Value Placeholder-এর জায়গায় বসবে।
৪. commit()
নতুন Data Database-এ Save করবে।"""

#পরবর্তী বিষয়: একাধিক Data একসঙ্গে Insert
"""এতক্ষণ আমরা একটি করে Pet Insert করেছি। বাস্তবে 
অনেকগুলো Data একসঙ্গে Insert করতে হয়।
এর জন্য SQLite-এ executemany() ব্যবহার করা যায়।"""

"""pets = [
    ("Rocky", 2, "Dog"),
    ("Mimi", 1, "Cat"),
    ("Tommy", 3, "Dog")
]

cursor.executemany(
INSERT INTO pets (name, age, species)
VALUES (?, ?, ?)
, pets)

connection.commit()

#Practice

pets = [
    ("Birdy", 2, "Bird"),
    ("Bunny", 1, "Rabbit")
]

cursor.executemany(
INSERT INTO pets (name, age, species)
VALUES (?, ?, ?)
, pets)

connection.commit()

print("All Pets Added Successfully!")"""

#পরবর্তী Lesson: SELECT দিয়ে Data দেখা

#১. সব Data দেখা
import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

# Read all pets
cursor.execute("SELECT * FROM pets")
pets = cursor.fetchall()

for pet in pets:
    print(pet)

connection.close()


"""এখানে:
- SELECT → Data খুঁজে বের করে।
- * → সব Column।
- FROM pets → pets Table থেকে।
- fetchall() → সব Row নিয়ে আসে।"""