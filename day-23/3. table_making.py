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