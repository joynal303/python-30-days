"""Day 12 — Lesson 5: zip() Function
zip() ব্যবহার করা হয় দুই বা তার বেশি List-এর 
একই অবস্থানের (position) item একসাথে জোড়া লাগাতে।
ধরো, আমাদের দুইটি List আছে:"""
names = ["Abedin", "Rahim", "Jamal"]
ages = [28, 25, 33]

"""আমরা চাই:
- Abedin → 28
- Rahim → 25
- Jamal → 33
এটা zip() দিয়ে সহজে করা যায়:"""
names = ["Abedin", "Rahim", "Jamal"]
ages = [28, 25, 33]
result = zip(names, ages)
print(list(result))

"""zip() কোথায় কাজে লাগে?
এটি বাস্তবে খুব useful। যেমন 
তোমার Student Management System-এ যদি আলাদা List থাকে:"""

names = ["Abedin", "Rahim", "Jamal"]
goals = ["AI Engineer", "Web Developer", "Data Scientist"]
result = zip(names, goals)
print(list(result))

#practice
students = ["Abedin", "Rahim", "Jamal"]
marks = [85, 72, 90]
result = zip(students, marks)
print(list(result))

#এবার zip() ব্যবহার করে Name + Age + Goal একসাথে জোড়া লাগাও।
names = ["Abedin", "Rahim", "Jamal"]
ages = [28, 25, 33]
goals = ["AI Engineer", "Web Developer", "Data Scientist"]
result = zip(names, ages, goals)
print(list(result))