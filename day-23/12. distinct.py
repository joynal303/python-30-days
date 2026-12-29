#DISTINCT — Duplicate বাদ দিয়ে Data দেখা

"""ধরো, তোমার Database-এ Species আছে:Dog
Cat
Bird
Dog
Rabbit
Cat
তুমি শুধু আলাদা Species দেখতে চাও।"""
import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute("SELECT DISTINCT species FROM pets")
species = cursor.fetchall()

for item in species:
    print(item[0])

#এখানে DISTINCT Duplicate Data বাদ দিয়ে শুধু Unique Value দেখায়।
"""CRUD Operations — Revision
Database-এর চারটি প্রধান কাজকে CRUD বলা হয়।
Operation	SQL Command	কাজ
C — Create	INSERT	নতুন Data যোগ
R — Read	SELECT	Data দেখা
U — Update	UPDATE	Data পরিবর্তন
D — Delete	DELETE	Data মুছে ফেলা"""

