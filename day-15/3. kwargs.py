#**kwargs
"""এবার শিখব কীভাবে একটি Function-এ 
যেকোনো সংখ্যক Keyword Arguments গ্রহণ করা যায়।
এটি PetCare System-এর Doctor Profile, 
Student Information এবং User Account তৈরিতে কাজে লাগবে।"""

#১. **kwargs কেন প্রয়োজন?
#ধরো, তুমি একজন Student-এর Information সংরক্ষণ করতে চাও।

def student_info(name, age, department):
    print(name)
    print(age)

    print(department)

student_info("Abedin", 28, "CSE")
"""এখানে প্রতিটি তথ্যের জন্য আলাদা Parameter তৈরি করতে হয়েছে।
কিন্তু যদি Student-এর আরও অনেক তথ্য থাকে? 
যেমন Email, Phone, Address, CGPA ইত্যাদি?
এক্ষেত্রে **kwargs ব্যবহার করতে পারো।"""

#২. **kwargs কী?
"""**kwargs ব্যবহার করে একটি Function-এ 
ইচ্ছামতো সংখ্যক Keyword Arguments গ্রহণ করা যায়।"""
def student_info(**kwargs):
    print(kwargs)

student_info(name="Abedin", age=28, department="CSE")

"""- **kwargs একাধিক Keyword Argument গ্রহণ করেছে।
- Python এগুলোকে Dictionary হিসেবে সংরক্ষণ করেছে।
- kwargs নামটি পরিবর্তন করা যায়, কিন্তু ** চিহ্নটি গুরুত্বপূর্ণ।"""

#৩. Loop দিয়ে সব তথ্য Print করা
def student_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

student_info(name="Abedin", age=28, department="CSE", cgpa=3.57)
"""এখানে:
- kwargs.items() Dictionary-এর Key ও Value দেয়।
- key হলো তথ্যের নাম।
- value হলো সেই তথ্যের মান।"""
def doctor_profile(name, **details):
    print(f"Doctor Name: {name}")
    for key, value in details.items():
        print(f"{key}: {value}")

doctor_profile("Rahim", specialization="Veterinary", experience=5, phone="01700000000")
#৫. *args বনাম **kwargs

"""বিষয়	*args	**kwargs
গ্রহণ করে	Positional Arguments	Keyword Arguments
সংরক্ষণ করে	Tuple	Dictionary
উদাহরণ	10, 20, 30	name="Abedin"""

#practice
def pet_profile(pet_name, **kwargs):
    print(f"Pet Name: {pet_name}")
    for name, value in kwargs.items():
        print(f"{name}: {value}")

pet_profile("Tommy", age=3, color="Brown", food="Chicken", owner="Abedin")

"""খেয়াল করো, Function-এর Parameter-এর ক্রম গুরুত্বপূর্ণ:
1. Normal Parameter
2. *args
3. **kwargs"""
def pet_treatment(pet_name, *costs, **details):
    total_cost = sum(costs)
    print(f"Pet Name: {pet_name}")
    print(f"Total Treatment Cost: {total_cost} BDT")
    print("Pet Information:")
    for key, value in details.items():
        print(f"{key}: {value}")

pet_treatment("Tommy", 500, 300, 700, age=3, color="Brown", owner="Abedin")

#৪. গুরুত্বপূর্ণ বিষয়: Argument Unpacking
"""আগে আমরা সরাসরি Argument পাঠিয়েছি। 
এবার List ও Dictionary থেকেও Argument পাঠাতে পারি।"""

def student_info(name, *marks, **details):
    print(f"Name: {name}")
    print(f"Marks: {marks}")
    print(f"Details: {details}")

student_marks = [80, 85, 90]
student_details = {"age": 28, "department": "CSE"}

student_info("Abedin", *student_marks, **student_details)

"""এখানে:
- *student_marks List-এর প্রতিটি Item-কে 
আলাদা Argument হিসেবে পাঠায়।
- **student_details Dictionary-এর Key-Value 
জোড়াগুলোকে Keyword Argument হিসেবে পাঠায়।"""

#practice
#Student Management System
def student_report(name, *marks, **details):
    total = sum(marks)
    total_subjects = len(marks)
    average = total / total_subjects
    print(f"Student Name: {name}")
    print(f"Total Marks: {total}")
    print(f"Total Subjects: {total_subjects}")
    print(f"Average Marks: {average}")
    for key, value in details.items():
        print(f"{key}: {value}")

student_report("Abedin", 80, 85, 90, 95, age=28, department="CSE", goal="AI Engineer")