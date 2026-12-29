#Data delete from table

import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()

cursor.execute(
    "DELETE FROM pets WHERE name = ?",
    ("Bunny",)
)

connection.commit()
print("Pet deleted Successfully!")

connection.close()