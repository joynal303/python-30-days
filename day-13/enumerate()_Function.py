#কেন enumerate() প্রয়োজন?

students = ["Abedin", "Rahim", "Jamal"]
for i in range(len(students)):
    print(i, students[i])
#same
students = ["Abedin", "Rahim", "Jamal"]
for index, name in enumerate(students):
    print(index, name)

#তুমি চাইলে index 1 থেকে শুরু করতেও পারো:
students = ["Abedin", "Rahim", "Jamal"]

for index, name in enumerate(students, start=1):
    print(index, name)

#এটা Student Management System, menu, ranking, table/list display ইত্যাদিতে অনেক কাজে লাগে।

#Practice
fruits = ["Apple", "Mango", "Banana", "Orange"]
for index, name in enumerate(fruits, start=1):
    print(index, name)

#এবার sorted()-এর practice করি।
numbers = [45, 12, 89, 23, 7, 56]
result = sorted(numbers)
print(result)

numbers = [45, 12, 89, 23, 7, 56]
result = sorted(numbers, reverse=True)
print(result)
#sorted() নতুন List তৈরি করে; মূল List পরিবর্তন করে না। অর্থাৎ result সাজানো হয়েছে, কিন্তু numbers আগের মতো আছে।

#৪. String List-ও সাজানো যায়
names = ["Jamal", "Abedin", "Rahim"]
result = sorted(names)
print(result)

#practice
numbers = [45, 12, 89, 23, 7, 56]
result = sorted(numbers)
print(result)

#any(), যদি কমপক্ষে একটি item True হয়, তাহলে True দেয়।
numbers = [2, 4, 7, 8]

result = any(
    num % 2 != 0
    for num in numbers
)

print(result)

#all(), যদি সবগুলো item True হয়, তাহলে True দেয়।
numbers = [2, 4, 6, 8]
result = all(
    num % 2 == 0
    for num in numbers
)
print(result)

#any() ব্যবহার করে check করো—কোনো একটি সংখ্যা বিজোড় কি না।
numbers = [10, 20, 30, 45]
result = any(
    num % 2 != 0
    for num in numbers
)
print(result)

#পরের Topic: set() দিয়ে Duplicate Remove
#numbers = [10, 20, 10, 30, 20, 40]
#এখানে 10 এবং 20 দুইবার আছে। set() ব্যবহার করে duplicate বাদ দিতে পারি:
numbers = [10, 20, 10, 30, 20, 40]
unique_numbers = set(numbers)
print(unique_numbers)

"""বাস্তবে কোনো data-তে একই তথ্য একাধিকবার থাকলে duplicate বাদ দিতে set() খুব কাজে লাগে। যেমন:
- duplicate student ID বাদ দেওয়া
- একই নাম একাধিকবার থাকলে unique names বের করা
- dataset cleaning
- কোনো List-এ unique value বের করা"""

numbers = [5, 10, 5, 20, 10, 30, 20]
Set_result = set(numbers)
print(Set_result)

#Topic: Counter, এবার আমরা দেখব কোনো List-এ কোন value কতবার আছে।
from collections import Counter
numbers = [10, 20, 10, 30, 20, 10]
result = Counter(numbers)
print(result)
"""Data analysis-এ কোনো value কতবার এসেছে সেটা বের করতে খুব কাজে লাগে। যেমন:
- কোন student-এর grade কতবার এসেছে
- কোন শব্দ সবচেয়ে বেশি এসেছে
- dataset-এ কোন category কতবার আছে"""

#Practice, Counter ব্যবহার করে প্রতিটি fruit কতবার আছে বের করো।
from collections import Counter
fruits = ["apple", "banana", "apple", "orange", "banana", "apple"]
counter_result = Counter(fruits)
print(counter_result)

#পরের Topic: Counter.most_common(), কোন value সবচেয়ে বেশি আছে সেটা বের করতে most_common() ব্যবহার করা যায়।
from collections import Counter
fruits = [
    "apple",
    "banana",
    "apple",
    "orange",
    "banana",
    "apple"
]
counter_result = Counter(fruits)
print(counter_result.most_common())

#practice
numbers = [10, 20, 10, 30, 20, 10, 40, 20]
most_common_result = Counter(numbers)
print(most_common_result.most_common(1))

#min() → সবচেয়ে ছোট value
numbers = [45, 12, 89, 23, 7, 56]
result = min(numbers)
print(result)

#max() → সবচেয়ে বড় value
numbers = [45, 12, 89, 23, 7, 56]
result = max(numbers)
print(result)
#এগুলো AI/Data Science-এও অনেক কাজে লাগে, যেমন কোনো dataset-এর minimum ও maximum value বের করা।

#sum() দিয়ে একটি list বা iterable-এর সব সংখ্যার যোগফল বের করা যায়।
numbers = [10, 20, 30, 40, 50]
result = sum(numbers)
print(result)

#len() koyta sonkha ace seta berkore
numbers = [10, 20, 30, 40, 50]
total = sum(numbers)
count = len(numbers)
average = total / count
print(total)
print(count)
print(average)

#এর পরের topic: abs() — absolute value।
"""abs() দিয়ে কোনো সংখ্যার absolute value বের করা হয়।
সহজভাবে বললে, সংখ্যাটি 0 থেকে কত দূরে আছে সেটা পাওয়া যায়।
 তাই negative number হলেও result positive হয়।"""
number = 25
result = abs(number)
print(result)

numbers = [-10, 25, -7]
for i in numbers:
    print(abs(i))

#round(), round() দিয়ে কোনো decimal number-কে কাছাকাছি পূর্ণসংখ্যা বা নির্দিষ্ট decimal place-এ round করা যায়।
number = 3.7
result = round(number)
print(result)
#round(number, 2) মানে decimal-এর পরে ২ ঘর রাখবে।
number = 3.14159
result = round(number, 2)
print(result)

#reversed(), reversed() দিয়ে কোনো sequence-এর ক্রম উল্টে দেওয়া যায়।
numbers = [10, 20, 30, 40, 50]
result = reversed(numbers)
print(list(result))
"""এখানে reversed() সরাসরি list দেয় না,
 তাই সাধারণত list() দিয়ে list বানিয়ে নিই।
String-এর ক্ষেত্রেও ব্যবহার করা যায়:"""

#reverse() আর reversed() এক নয়
numbers = [10, 20, 30, 40, 50]
numbers.reverse()
print(numbers)
#reverse() original list পরিবর্তন করে।
numbers = [10, 20, 30, 40, 50]
result = reversed(numbers)
print(list(result))
print(numbers)
"""reverse() → original list পরিবর্তন করে
reversed() → উল্টো sequence দেয়, original পরিবর্তন করে না"""

"""ঠিক আছে, এবার Day 13 — type() এবং isinstance() শিখি। 
এগুলো দিয়ে কোনো value কোন ধরনের data তা যাচাই করা যায়।"""
#type()
name = "Abedin"
age = 28
marks = 85.5
print(type(name))
print(type(age))
print(type(marks))

#isinstance(), isinstance() দিয়ে কোনো value নির্দিষ্ট data type-এর কিনা True/False আকারে যাচাই করা যায়।
age = 28
result = isinstance(age, int)
print(result)
#type() → কী type?
#isinstance() → এই type-এর কিনা?

#practice
name = "Abedin"
age = 28
marks = 85.5

print(type(name))
print(type(age))
print(type(marks))

result = isinstance(name, str)
print(result)
result = isinstance(age, int)
print(result)
result = isinstance(marks, float)
print(result)

#ord(), ord() একটি character-এর Unicode number বের করে।
char = "A"
result = ord(char)
print(result)

char = "a"
result = ord(char)
print(result)
#অর্থাৎ "A" এবং "a"-এর Unicode number আলাদা।

#chr(), chr() Unicode number থেকে আবার character তৈরি করে।
number = 65
result = chr(number)
print(result)

number = 97
result = chr(number)
print(result)

#ord() → character → number
#chr() → number → character

#range(start, stop, step)

for i in range(2, 11, 2):
    print(i)

"""এখানে:
- 2 → কোথা থেকে শুরু
- 11 → কোথায় থামবে (11 included নয়)
- 2 → কত করে বাড়বে"""

#উল্টো দিকে যাওয়া, step negative হলে পিছনের দিকে যেতে পারি:
for i in range(10, 0, -2):
    print(i)

#numerate()-এর সাথে start ব্যবহার
students = ["Abedin", "Rahim", "Jamal"]
for serial, name in enumerate(students, start=1):
    print(f"{serial}. {name}")
#এটা বাস্তবে অনেক কাজে লাগে—যেমন student list, product list, menu item, search result ইত্যাদিতে numbering দিতে।
students = ["Abedin", "Rahim", "Jamal"]
for serial, name in enumerate(students):
    print(f"{serial}. {name}")

#practice
fruits = ["Apple", "Mango", "Banana", "Orange"]
for serial, name in enumerate(fruits, start=1):
    print(f"{serial}. {name}")

#zip() + enumerate()
names = ["Abedin", "Rahim", "Jamal"]
ages = [28, 25, 33]
for index, (name, age) in enumerate(zip(names, ages), start=1):
    print(f"{index}. {name} - {age}")

#practice
students = ["Abedin", "Rahim", "Jamal"]
marks = [90, 85, 95]
for index, (name, mark) in enumerate(zip(students, marks), start=1):
    print(f"{index}. {name} - {mark}")