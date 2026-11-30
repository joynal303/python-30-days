#Day 10 — Step 11: Python Built-in Modules
"""Python-এর মধ্যে আগে থেকেই অনেক Module তৈরি করা আছে।
 এগুলো ব্যবহার করতে আলাদা করে তৈরি করতে হয় না।
 যেমন:
- math → গণিতের কাজ
- random → Random number
- datetime → Date ও Time
- os → Operating system-এর কাজ"""

#Step 11 Module: math
import math

print(math.sqrt(25))
print(math.pow(2, 3))
print(math.pi)
print(math.ceil(4.3))
print(math.floor(4.8))

#tep 12 — Random Module
import random
print(random.randint(1, 6))
print(random.randint(1, 10))
print(random.randrange(1, 10))
print(random.choice(["Python", "Java", "C++"]))

#Step 13 — datetime Module
import datetime

current_date = datetime.date.today()
current_time = datetime.datetime.now()

print("Today's Date:", current_date)
print("Current Date & Time:", current_time)

#Step 14 — Date থেকে Year, Month, Day
print("Year:", current_date.year)
print("Month:", current_date.month)
print("Day:", current_date.day)

#Step 15 — os Module
import os

print(os.getcwd())
print(os.listdir())

#Step 16 — os দিয়ে Folder তৈরি করা
"""import os

os.mkdir("practice_folder")

print("Folder created successfully!")"""

#Day 10 — Step 17: Folder Delete করা
"""import os

os.rmdir("practice_folder")

print("Folder deleted successfully!")"""

#Step 18 — os.path.exists()
import os

if os.path.exists("README.md"):
    print("File exists!")
else:
    print("File not found!")

#Step 19 — os.path.isfile() এবং os.path.isdir(), এবার File এবং Folder আলাদাভাবে চেনা শিখব।
import os

print(os.path.isfile("README.md"))
print(os.path.isdir("day-01"))
"""os.path.isfile() → নির্দিষ্ট path একটি File কি না পরীক্ষা করে।
os.path.isdir() → নির্দিষ্ট path একটি Directory/Folder কি না পরীক্ষা করে।"""

#Step 20 — os.rename() দিয়ে Rename করা
"""import os
os.rename("old_name.txt", "new_name.txt")"""
#Step 21 — os.remove() দিয়ে File Delete করা
"""import os

os.remove("test.txt")

print("File deleted successfully!")"""

#Step 22 — random.shuffle() এবং random.sample()
#১. random.shuffle(), List-এর Item-গুলো এলোমেলোভাবে সাজিয়ে দেয়।
import random

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(numbers)
#মনে রাখবে, shuffle() মূল List-টিকেই পরিবর্তন করে।

#২. random.sample(), একটি List থেকে নির্দিষ্ট সংখ্যক Item Randomly নির্বাচন করে নতুন List দেয়।
import random

numbers = [1, 2, 3, 4, 5]
result = random.sample(numbers, 3)
print(result)
#খানে মূল List পরিবর্তন হয় না এবং একই নির্বাচন-এ কোনো Item পুনরাবৃত্তি হয় না।

