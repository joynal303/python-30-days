#Database থেকে নির্দিষ্ট সংখ্যক Row দেখতে LIMIT ব্যবহার হয়।
import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM pets LIMIT 2")
pets = cursor.fetchall()

for pet in pets:
    print(pet)

#এটি সর্বোচ্চ ২টি Pet দেখাবে।