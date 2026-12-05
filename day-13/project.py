#Project — Student Marks Analyzer
"""Student-এর নাম ও Marks সংরক্ষণ করবে।
Serial number-সহ Student list দেখাবে।
প্রত্যেক Student-এর Grade নির্ধারণ করবে।
Total ও Average Marks বের করবে।
Highest ও Lowest Marks বের করবে।
Pass ও Fail Student শনাক্ত করবে।"""

"""#Student Data
students = ["Abedin", "Rahim", "Jamal", "Karim", "Hasan"]
marks = [90, 65, 45, 85, 35]

#Student List, zip() এবং enumerate()
for index, (name, marks) in enumerate(zip(students, marks), start=1):
    print(f"{index}. {name} - {marks}")

students = ["Abedin", "Rahim", "Jamal", "Karim", "Hasan"]
marks = [90, 65, 45, 85, 35]
for name, mark in zip(students, marks):
    if mark >= 80:
        grade = "A+"
    elif mark >= 70:
        grade = "A"
    elif mark >= 60:
        grade = "A-"
    elif mark >= 50:
        grade = "B"
    elif mark >= 40:
        grade = "C"
    else:
        grade = "Fail"
    print(f"{name} - {mark} - {grade}")

students = ["Abedin", "Rahim", "Jamal", "Karim", "Hasan"]
marks = [90, 65, 45, 85, 35]
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)

students = ["Abedin", "Rahim", "Jamal", "Karim", "Hasan"]
marks = [90, 65, 45, 85, 35]
pass_count = 0
fail_count = 0
for name, mark in zip(students, marks):
    if mark >= 40:
        pass_count += 1
    else:
        fail_count += 1
print("Total Pass:", pass_count)
print("Total Fail:", fail_count)"""

#Student Data
students = ["Abedin", "Rahim", "Jamal", "Karim", "Hasan"]
marks = [90, 65, 45, 85, 35]

#Student List, zip() এবং enumerate()
for index, (name, marks) in enumerate(zip(students, marks), start=1):
    print(f"{index}. {name} - {marks}")
# Student Data
students = ["Abedin", "Rahim", "Jamal", "Karim", "Hasan"]
marks = [90, 65, 45, 85, 35]

# Student List and Grade System
print("===== Student Results =====")
for index, (name, mark) in enumerate(zip(students, marks), start=1):
    if mark >= 80:
        grade = "A+"
    elif mark >= 70:
        grade = "A"
    elif mark >= 60:
        grade = "A-"
    elif mark >= 50:
        grade = "B"
    elif mark >= 40:
        grade = "C"
    else:
        grade = "Fail"
    print(f"{index}. {name} - {mark} - {grade}")

# Marks Analysis
total = sum(marks)
average = total / len(marks)
highest = max(marks)
lowest = min(marks)

# Pass and Fail Count
pass_count = 0
fail_count = 0
for mark in marks:
    if mark >= 40:
        pass_count += 1
    else:
        fail_count += 1

# Final Report
print("\n===== Marks Analysis =====")
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Total Pass:", pass_count)
print("Total Fail:", fail_count)