#১. *args কেন প্রয়োজন?
#ধরো, তুমি একটি Function তৈরি করেছ, যেটি দুটি সংখ্যা যোগ করবে।
def add_numbers(a, b):
    print(a + b)
add_numbers(10, 20)

"""কিন্তু এখন যদি ৫টি বা ১০টি সংখ্যা যোগ করতে চাও? 
তাহলে প্রতিটি সংখ্যার জন্য আলাদা Parameter তৈরি করতে হবে।
এ সমস্যার সমাধান হলো *args।"""
#২. *args কী?
#*args ব্যবহার করে একটি Function-এ ইচ্ছামতো সংখ্যক Positional Arguments পাঠানো যায়।
def add_numbers(*args):
    print(args)
add_numbers(10, 20, 30, 40, 50)
"""*args সব Arguments গ্রহণ করছে।
Python এগুলোকে একটি Tuple হিসেবে সংরক্ষণ করছে।
args নামটি পরিবর্তন করা যায়, কিন্তু * চিহ্নটি গুরুত্বপূর্ণ।"""

#৩. *args দিয়ে যোগফল বের করা
def add_numbers(*args):
    total = 0
    for number in args:
        total += number
    print(f"Total: {total}")
add_numbers(10, 20, 30, 40, 50)

#৪. *args এবং Normal Parameter একসঙ্গে, একই Function-এ Normal Parameter ও *args ব্যবহার করা যায়।
def student_info(name, *marks):
    print(f"Student Name: {name}")
    print(f"Marks: {marks}")

student_info("Abedin", 80, 85, 90, 95)

#৫. বাস্তব Project Example, ধরো, তোমার PetCare System-এ একটি পোষা প্রাণীর বিভিন্ন চিকিৎসার খরচ যোগ করতে হবে।
def calculate_treatment_cost(pet_name, *costs):
    total = sum(costs)
    print(f"Pet Name: {pet_name}")
    print(f"Total Treatment Cost: {total} BDT")

calculate_treatment_cost("Tommy", 500, 300, 700, 200)

#practice
"""def student_result(name, *marks):
    total_mark = sum(marks)
    total_subject = len(marks)
    Aarage = total_mark/total_subject
    print(f"Name:{name}-> Total Marks: {total_mark}-> Avarage: {Aarage}")
student_result("Abedin", 80, 85, 90, 95, 100)"""

def student_result(name, *marks):
    total_marks = sum(marks)
    total_subjects = len(marks)
    average = total_marks / total_subjects
    print(f"Student Name: {name}")
    print(f"Total Marks: {total_marks}")
    print(f"Total Subjects: {total_subjects}")
    print(f"Average Marks: {average}")

student_result("Abedin", 80, 85, 90, 95, 100)