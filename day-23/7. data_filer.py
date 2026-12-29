#WHERE দিয়ে Data Filter করা
"""ধরো, আমাদের Database-এ ১০০টি Pet আছে। 
আমরা শুধু যেসব Pet-এর বয়স ২ বছর, তাদের দেখতে চাই।"""

import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM pets WHERE age = ?", (2,))
pets = cursor.fetchall()

for pet in pets:
    print(pet)

connection.close()
"""WHERE-এর আরও কিছু ব্যবহার
SQL Query	কাজ
WHERE age = 2	বয়স ২
WHERE age > 2	বয়স ২-এর বেশি
WHERE age < 2	বয়স ২-এর কম
WHERE species = 'Dog'	শুধু Dog
WHERE age >= 2	বয়স ২ বা বেশি"""

#পরবর্তী বিষয়: ORDER BY

"""Database-এর Data সাজানোর জন্য ORDER BY ব্যবহার হয়।
cursor.execute("SELECT * FROM pets ORDER BY age ASC")
- ASC → ছোট থেকে বড়।
- DESC → বড় থেকে ছোট।

ASC বনাম DESC
Command	সাজানোর নিয়ম
ASC	ছোট → বড়
DESC	বড় → ছোট"""

