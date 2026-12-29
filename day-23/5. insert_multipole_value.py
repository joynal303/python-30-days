#পরবর্তী বিষয়: একাধিক Data একসঙ্গে Insert
"""এতক্ষণ আমরা একটি করে Pet Insert করেছি। বাস্তবে 
অনেকগুলো Data একসঙ্গে Insert করতে হয়।
এর জন্য SQLite-এ executemany() ব্যবহার করা যায়।"""
import sqlite3
connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()
pets = [
    ("Rocky", 2, "Dog"),
    ("Mimi", 1, "Cat"),
    ("Tommy", 3, "Dog")
]

cursor.executemany("""
INSERT INTO pets (name, age, species)
VALUES (?, ?, ?)
""", pets)

connection.commit()
print("Successfully Insert Multipole value!")
