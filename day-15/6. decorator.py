#১. Decorator কী?
"""Decorator হলো Python-এর এমন একটি 
Feature, যার মাধ্যমে আমরা কোনো Function-এর 
মূল Code পরিবর্তন না করেই তার সঙ্গে নতুন Functionality যোগ করতে পারি।
ধরো, তোমার একটি Function আছে। তুমি চাও Function চালু হওয়ার আগে "Welcome!" 
এবং চালু হওয়ার পরে "Thank You!" দেখাবে।
এটি Decorator দিয়ে করা যায়।"""

#২. প্রথমে Function as Object বুঝি
#Python-এ Function-কে Variable-এর মধ্যে রাখা যায়।
def greet():
    print("Hello Abedin!")

my_function = greet
my_function()

"""এখানে greet Function-টিকে my_function Variable-এ রেখেছি।
লক্ষ করো, greet লিখেছি, greet() নয়। 
অর্থাৎ Function-টি Execute করিনি, শুধু Reference রেখেছি।"""

#৩. Function-এর মধ্যে Function
#একটি Function-এর ভেতরে আরেকটি Function তৈরি করা যায়।
def outer_function():
    def inner_function():
        print("This is Inner Function")
    inner_function()
outer_function()

"""এখন এই দুইটি Concept মনে রাখো:
- Function-কে Variable-এ রাখা যায়।
- Function-এর ভেতরে Function তৈরি করা যায়।
এগুলো Decorator তৈরির ভিত্তি।"""

def outer_function():
    def inner_function():
        print("Welcome to Python!")
    return inner_function

my_function = outer_function()
my_function()

"""() দিইনি। তাই Function-এর Reference Return হয়েছে।
return inner_function()
লিখলে Function Execute হতো এবং তার Result Return হতো।"""

#Decorator তৈরি করি
def my_decorator(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper

def greet():
    print("Hello Abedin!")

new_function = my_decorator(greet)
new_function()

"""কী ঘটল?
1. greet Function-টি my_decorator()-এ পাঠানো হলো।
2. wrapper() Function তৈরি হলো।
3. func() দিয়ে আসল greet() Function চালানো হলো।
4. Wrapper-এর মাধ্যমে আগে ও পরে নতুন কাজ যোগ হলো।
এটাই Decorator-এর মূল ধারণা।"""

#এবার Decorator-এর Shortcut Syntax: @
def my_decorator(func):
    def wrapper():
        print("Before Function")
        func()
        print("After Function")
    return wrapper
#greet = my_decorator(greet)
@my_decorator
def greet():
    print("Hello!")

greet()

#practice
"""def welcome_decorator(decoretor_function):
    def print_function():
        print("Before Function, Welcome!")
        decoretor_function()
        print("After Function, Welcome!")
    return print_function

@welcome_decorator
def thank():
    print("Thank You!")

thank()"""

def welcome_decorator(func):
    def wrapper():
        print("Before Function, Welcome!")
        func()
        print("After Function, Welcome!")
    return wrapper

@welcome_decorator
def thank():
    print("Thank You!")

thank()


#Decorator with Function Arguments
"""আগের Decorator-এ আমাদের greet() 
Function-এর কোনো Parameter ছিল না।
কিন্তু যদি Function-এর Parameter থাকে?"""

"""def greet(name):
    print(f"Hello, {name}!")

greet("Abedin")"""

def my_decorator(func):
    def wrapper(name):
        print("Before Function")
        func(name)
        print("After Function")
    return wrapper

@my_decorator
def greet(name):
    print(f"Hello, {name}!")

greet("Abedin")

#যেকোনো সংখ্যক Argument গ্রহণ করা
"""প্রতিটি Function-এর Parameter আলাদা হতে পারে। 
তাই Wrapper-এ *args এবং **kwargs ব্যবহার করা হয়।"""

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before Function")
        func(*args, **kwargs)
        print("After Function")
    return wrapper

@my_decorator
def student_info(name, age, goal):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Goal: {goal}")

student_info("Abedin", 28, goal="AI Engineer")

#practice
def payment_decorator (func):
    def wrapper(*args, **kwargs):
        print("Payment Processing...")
        func(*args, **kwargs)
        print("Payment Completed!")
    return wrapper

@payment_decorator
def payment(customer, amount):
    print(f"Customer Name: {customer}")
    print(f"Amount: {amount}")

payment("Abedin", 30000)

#Wrapper যদি কোনো Value Return করে, তাহলে সেটি ধরে রাখতে হবে।
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before Function")
        result = func(*args, **kwargs)
        print("After Function")
        return result
    return wrapper

@my_decorator
def add(a, b):
    return a + b

result = add(10, 20)
print("Result:", result)