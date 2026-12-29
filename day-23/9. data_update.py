#UPDATE — Data পরিবর্তন করা
#ধরো, Rocky-এর বয়স ২ বছর থেকে ৩ বছর করতে চাই।
import sqlite3

connection = sqlite3.connect("petcare.db")
cursor = connection.cursor()
cursor.execute(
    "UPDATE pets SET age = ? WHERE name = ?",
    (3, "Rocky")
)

connection.commit()
print("Pet update Successfully!")

"""কীভাবে কাজ করে?
- UPDATE pets → কোন Table পরিবর্তন করবে।
- SET age = ? → বয়স পরিবর্তন করবে।
- WHERE name = ? → শুধু Rocky-কে খুঁজবে।
- (3, "Rocky") → নতুন বয়স ও নাম।
WHERE না দিলে Table-এর সব Pet-এর বয়স পরিবর্তন হয়ে যেতে পারে।"""