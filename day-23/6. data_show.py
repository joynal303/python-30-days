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