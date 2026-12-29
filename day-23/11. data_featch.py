#পরবর্তী বিষয়: fetchone() বনাম fetchall()
"""- fetchone() → শুধু একটি Row নিয়ে আসে।
- fetchall() → সব Row নিয়ে আসে।
এখানে আনতে (Fetch) বলতে Database থেকে Data বের করে 
দেখা বা Python-এ নিয়ে আসা বোঝায়।"""

#১. fetchone() — একটি রেকর্ড দেখাবে

import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM pets")
pet = cursor.fetchone()
print(pet)

#২. fetchall() — সব রেকর্ড দেখাবে

cursor.execute("SELECT * FROM pets")
pets = cursor.fetchall()
print(pets)

"""SQL / Python	কাজ
SELECT	Data খুঁজে বের করা
fetchone()	একটি Row আনা
fetchall()	সব Row আনা
DELETE	Data মুছে ফেলা"""

"""আমাদের Table Structure:
Index	Column
pet[0]	id
pet[1]	name
pet[2]	age
pet[3]	species"""

#এবার নতুন বিষয়: COUNT()

"""Database-এ মোট কতগুলো Pet আছে, 
সেটা জানতে SQL-এর COUNT() ব্যবহার করা হয়।"""

cursor.execute("SELECT COUNT(*) FROM pets")
total_pets = cursor.fetchone()

print("Total Pets:", total_pets[0])

"""ব্যাখ্যা:
- COUNT(*) → মোট Row গণনা করে।
- fetchone() → গণনার ফলাফল নিয়ে আসে।
- total_pets[0] → মোট সংখ্যাটি বের করে।"""

#WHERE দিয়ে Dog প্রজাতির Row গুলো Filter করতে হবে।

cursor.execute(
    "SELECT COUNT(*) FROM pets WHERE species = ?",
    ("Dog",)
)

total_dogs = cursor.fetchone()
print("Total Dogs:", total_dogs[0])

"""কীভাবে কাজ করছে?
- COUNT(*) → Row গণনা করবে।
- WHERE species = ? → শুধু Dog নির্বাচন করবে।
- ("Dog",) → Dog-কে Parameter হিসেবে পাঠাবে।"""

#LIKE — নির্দিষ্ট Pattern দিয়ে Search
#ধরো, Pet-এর নাম M দিয়ে শুরু এমন সব Pet খুঁজতে চাও।

cursor.execute(
    "SELECT * FROM pets WHERE name LIKE ?",
    ("M%",)
)
total_M= cursor.fetchone()
print("Total Dogs:", total_M[0])

"""এখানে:
- LIKE → Pattern অনুযায়ী Search করে।
- M% → M দিয়ে শুরু, এরপর যেকোনো সংখ্যক অক্ষর থাকতে পারে।
- % → যেকোনো সংখ্যক অক্ষর বোঝায়।"""