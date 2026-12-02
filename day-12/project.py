#Final Challenge — Student Marks Analyzer

"""এবার list comprehension + lambda + map() + filter() + zip() একসাথে ব্যবহার করব।"""
#Step 1 — Data
names = ["Abedin", "Rahim", "Jamal", "Karim"]
marks = [85, 45, 72, 90]

#Step 2 — zip()
zip_result = zip(names, marks)
print(list(zip_result))

#Step 3 — filter()
zip_result = zip(names, marks)
filter_result = filter(
    lambda student: student[1] >= 50,
    zip_result
)
print(list(filter_result))

#Step 4 — map()
map_result = map(
    lambda student: (student[0], student[1] + 5),
    filter_result
)
print(list(map_result))

#তাই পুরো Step 3 + Step 4 এভাবে করা ভালো:
zip_result = zip(names, marks)
filter_result = filter(
    lambda student: student[1] >= 50,
    zip_result
)
map_result = map(
    lambda student: (student[0], student[1] + 5),
    filter_result
)
print(list(map_result))

#List Comprehension 
students = [
    ("Abedin", 90),
    ("Jamal", 77),
    ("Karim", 95)
]
result = [
    f"{name}: {mark}"
    for name, mark in students
]
print(result)