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

