"""with open() — File নিরাপদভাবে খোলা।
read(), readline(), readlines()।
write() এবং append()।
CSV File তৈরি ও পড়া।
CSV দিয়ে ছোট Student Management Project।"""

#Lesson 1: with open()
#আগে আমরা এভাবে File খুলতাম:
"""file = open("student.txt", "r")
data = file.read()
file.close()"""
#কিন্তু Python-এ আরও ভালো পদ্ধতি আছে:
"""with open("student.txt", "r") as file:
    data = file.read()
    print(data)"""

"""কাজ শেষে File স্বয়ংক্রিয়ভাবে Close হয়ে যায়।
আলাদাভাবে file.close() লিখতে হয় না।
এটি নিরাপদ ও প্রচলিত পদ্ধতি।"""

#Practice
with open("day-11/student.txt", "r") as file:
    data = file.read()
    print(data)

#Lesson 2: read(), readline(), readlines()
"""এই তিনটিই File থেকে data পড়ার জন্য ব্যবহার হয়,
 কিন্তু কাজের ধরন আলাদা।
1️⃣ read()
পুরো File একসাথে পড়ে।"""
with open("day-11/student.txt", "r") as file:
    data = file.read()
    print(data)
"""
2️⃣ readline()
একবারে একটি line পড়ে।"""
with open("day-11/student.txt", "r") as file:
    print(file.readline())
#আবার readline() দিলে পরের line পড়বে:
"""3️⃣ readlines()
সব line পড়ে একটি list হিসেবে দেয়।"""
with open("day-11/student.txt", "r") as file:
    data = file.readlines()
    print(data)


#Lesson 3: write() — File-এ লেখা
with open("day-11/student.txt", "w") as file:
    file.write("Hello Python!")
#\n দিয়ে একাধিক line
with open("day-11/student.txt", "w") as file:
    file.write("Name: Abedin\n")
    file.write("Age: 28\n")
    file.write("Goal: AI Engineer\n")

#Lesson 4: append() — File-এর শেষে নতুন Data যোগ করা
with open("day-11/student.txt", "a") as file:
    file.write("Phone: 01700000000\n")
""""a" মানে append — অর্থাৎ আগের data মুছে না দিয়ে শেষে নতুন data যোগ করা।"""

