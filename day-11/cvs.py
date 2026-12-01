#Lesson 5: CSV কী?
#CSV = Comma-Separated Values
"""CSV হলো এমন একটি text file যেখানে data সাধারণত comma , দিয়ে আলাদা থাকে।"""
"""Name,Age,Goal
Abedin,28,AI Engineer
Rahim,25,Web Developer
Karim,27,Python Developer"""
#Python-এ CSV নিয়ে কাজ করার জন্য built-in csv module আছে।
"""import csv

with open("day-11/students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Age", "Goal"])
    writer.writerow(["Abedin", 28, "AI Engineer"])
    writer.writerow(["Rahim", 25, "Web Developer"])"""

#এখন CSV থেকে Data Read করব
"""import csv

with open("day-11/students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)"""

"""খেয়াল করো, CSV থেকে পড়ার সময় 28 এবং 25 string হিসেবে আসে।
কেন for row in reader?
CSV-র প্রতিটি row একে একে পাওয়ার জন্য।"""

#Lesson 6: csv.DictReader, কিন্তু DictReader ব্যবহার করলে column-এর নাম ব্যবহার করে data পাওয়া যায়।
"""import csv

with open("day-11/students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["Name"])
        print(row["Age"])
        print(row["Goal"])"""
"""কেন এটা useful?
ধরো CSV-তে অনেকগুলো column আছে:
Name,Age,Goal,Country,Email
তাহলে list-এর index মনে রাখার দরকার নেই। সরাসরি:
row["Email"]
দিয়ে Email পাওয়া যাবে।"""

"""import csv

with open("day-11/students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["Name"])
        print(row["Goal"])
#print(row["Name"], "-", row["Goal"])"""

#Lesson 7: csv.DictWriter
import csv

with open("day-11/students2.csv", "w", newline="") as file:
    colums = ["Name", "Age", "Goal"]

    writer = csv.DictWriter(file, fieldnames=colums)

    writer.writeheader()

    writer.writerow({
        "Name": "Abedin",
        "Age": 28,
        "Goal": "AI Engineer"
    })

    writer.writerow({
        "Name": "Rahim",
        "Age": 25,
        "Goal": "Web Developer"
    })

    writer.writerow({
        "Name": "Joy",
        "Age": 26,
        "Goal": "Cybersecurity Expert"
    })

#practice
