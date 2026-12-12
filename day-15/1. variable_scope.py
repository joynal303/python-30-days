#১. Variable Scope কী?
"""Variable Scope হলো—একটি Variable Python 
প্রোগ্রামের কোন জায়গা থেকে ব্যবহার করা যাবে, 
সেটি নির্ধারণ করার নিয়ম।
Python-এ প্রধানত ৪ ধরনের Scope আছে:
1. Local Scope
2. Global Scope
3. Enclosing Scope
4. Built-in Scope
আজ প্রথমে Local ও Global Scope ভালোভাবে বুঝব।"""

#২. Local Scope, কোনো Function-এর ভেতরে Variable তৈরি করলে সেটি সাধারণত Local Variable হয়।
def my_function():
    name = "Abedin"
    print(name)

my_function(), #এখানে name Variable-টি শুধু my_function()-এর ভেতরে তৈরি হয়েছে।

def my_function():
    name = "Abedin"

my_function()
print(name), #Function-এর বাইরে থেকে ব্যবহার করলে, NameError: name 'name' is not defined, কারণ name একটি Local Variable। Function-এর বাইরে Python এটি খুঁজে পাচ্ছে না।

#৩. Global Scope, Function-এর বাইরে Variable তৈরি করলে সেটি Global Variable হয়।
name = "Abedin"

def my_function():
    print(name)

my_function()
print(name)
#এখানে name Global Variable। তাই Function-এর ভেতর ও বাইরে—দুই জায়গা থেকেই ব্যবহার করা যাচ্ছে।

#৪. Local বনাম Global, 
"""
বিষয়	Local	Global
কোথায় তৈরি হয়?	Function-এর ভেতরে	Function-এর বাইরে
কোথায় ব্যবহার করা যায়?	সাধারণত Function-এর ভেতরে	পুরো Module-এ
Lifetime	Function execution-এর সঙ্গে সম্পর্কিত	Module-এর lifetime-এর সঙ্গে সম্পর্কিত"""

#৫. Global Keyword, unction-এর ভেতর থেকে Global Variable-এর মান পরিবর্তন করতে global Keyword ব্যবহার করা হয়।
balance = 10000

def deposit():
    global balance
    balance += 5000

deposit()
print(balance)
"""এখানে global balance লেখার কারণে 
Function-এর ভেতর থেকে বাইরের balance 
পরিবর্তন করা সম্ভব হয়েছে।
মনে রাখবে: শুধু Global Variable পড়তে চাইলে 
global প্রয়োজন হয় না। কিন্তু সেটিকে Function-এর 
ভেতর থেকে নতুন মান দিতে চাইলে প্রয়োজন হয়।
"""


#আগে আমরা শিখেছি Local ও Global Scope। এবার শিখব Nested Function এবং nonlocal।
#১. Nested Function কী? একটি Function-এর ভেতরে আরেকটি Function তৈরি করাকে Nested Function বলে।

def outer_function():
    name = "Abedin"

    def inner_function():
        print(name)

    inner_function()

outer_function()

#২. Enclosing Scope কী?
"""Nested Function-এর ক্ষেত্রে Inner Function 
তার বাইরের Function-এর Variable ব্যবহার করতে পারে। 
এই বাইরের Function-এর Scope-কে Enclosing Scope বলে।"""

def outer_function():
    message = "Welcome to Python"

    def inner_function():
        print(message)

    inner_function()

outer_function()
#এখানে message হলো Enclosing Variable।

#৩. nonlocal Keyword, এবার ধরো, Inner Function থেকে Outer Function-এর Variable-এর মান পরিবর্তন করতে চাও।
def outer_function():
    balance = 10000

    def inner_function():
        nonlocal balance
        balance += 5000

    inner_function()
    print(balance)

outer_function()

#বাস্তব উদাহরণ: Bank Account
def bank_account():
    balance = 10000

    def deposit(amount):
        nonlocal balance
        balance += amount
        print(f"New Balance: {balance}")

    deposit(5000)
    deposit(3000)

bank_account()

#practice
def student_result():
    marks = 70
    
    def update_marks():
        nonlocal marks
        marks += 10

    update_marks()
    print(marks)

student_result()

    
