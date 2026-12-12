#১. Generator কী?

"""Generator হলো Python-এর এমন একটি বিশেষ Function, 
যেটি একবারে সব Data তৈরি না করে প্রয়োজন অনুযায়ী 
একটির পর একটি Value তৈরি করে।

Generator তৈরি করতে সাধারণত yield ব্যবহার করা হয়।"""

#সাধারণ Function:
def get_numbers():
    return [1, 2, 3, 4, 5]

numbers = get_numbers()
print(numbers)
#এখানে Function একবারে পুরো List Return করছে।

#Generator Function:
def get_numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

numbers = get_numbers()
print(numbers)
#<generator object get_numbers at ...>
"""কেন এমন Output?
কারণ Generator Function Call করলে 
সরাসরি সব Value পাওয়া যায় না। 
একটি Generator Object তৈরি হয়।"""

#৩. Generator থেকে Value বের করা
def get_numbers():
    yield 1
    yield 2
    yield 3

numbers = get_numbers()

print(next(numbers))
print(next(numbers))
print(next(numbers))
#প্রতিবার next() Call করলে Generator পরবর্তী Value দেয়।

"""yield এবং return-এর পার্থক্য:
return	yield
Function শেষ করে	Function সাময়িকভাবে থামায়
একটি Result Return করে	একাধিক Value দিতে পারে
Function আবার শুরু করা যায় না	আগের অবস্থান থেকে চালু হয়

৫. Generator কোথায় ব্যবহার হয়?
- বড় CSV বা Text File পড়তে।
- বিশাল Dataset Processing করতে।
- API থেকে Data ধাপে ধাপে নিতে।
- Memory Usage কমাতে।
- Data Streaming করতে।
AI Engineering-এ 
বড় Dataset নিয়ে কাজ করার সময় 
Generator বেশ কাজে আসে। """

#practice
def countdown():
    yield 5
    yield 4
    yield 3
    yield 2
    yield 1

num = countdown()
print(next(num))
print(next(num))
print(next(num))
print(next(num))
print(next(num))

#Lesson 9.2: Generator with Loop
#এতবার next() না লিখেও Loop দিয়ে সব Value পাওয়া যায়।

def countdown():
    yield 5
    yield 4
    yield 3
    yield 2
    yield 1

for num in countdown():
    print(num)

#practice
def even_numbers():
        yield 2
        yield 4
        yield 6
        yield 8
        yield 10
        yield 12
        yield 14
        yield 16
        yield 18
        yield 20
for numbers in even_numbers():
    print(numbers)

#or
def even_numbers():
    for number in range(2, 21, 2):
        yield number

for number in even_numbers():
    print(number)

"""এই Code কীভাবে কাজ করে?
- range(2, 21, 2) → 2 থেকে 20 পর্যন্ত 2 করে বাড়বে।
- yield number → প্রতিবার একটি সংখ্যা Generator থেকে দেবে।
- for number in even_numbers() → একটির পর একটি সংখ্যা সংগ্রহ করবে।
একটি গুরুত্বপূর্ণ বিষয়: Generator একবারে পুরো List তৈরি করে না। 
প্রয়োজন অনুযায়ী Value দেয়, 
ফলে বড় Data নিয়ে কাজ করার সময় Memory সাশ্রয় করতে পারে।"""

#Day 15 – Lesson 9.3: Generator Expression

"""আগে আমরা Generator Function তৈরি করেছি yield ব্যবহার করে। 
এবার আরও সহজ পদ্ধতি শিখব।
১. List Comprehension বনাম Generator Expression
List Comprehension:
numbers = [x for x in range(1, 6)]
print(numbers)

Output:
[1, 2, 3, 4, 5]

এখানে পুরো List তৈরি হয়।"""

#Generator Expression:
numbers = (x for x in range(1, 6))
print(numbers)

#২. Generator থেকে Value বের করা
numbers = (x for x in range(1, 6))

for number in numbers:
    print(number)
"""লক্ষ করো, List Comprehension-এ [] ব্যবহার করেছি, 
আর Generator Expression-এ () ব্যবহার করেছি।"""

#৩. বাস্তব উদাহরণ: Even Numbers
even_numbers = (x for x in range(2, 21) if x % 2 == 0)

for number in even_numbers:
    print(number)

"""পার্থক্য মনে রাখবে
List Comprehension	Generator Expression
[] ব্যবহার করে	() ব্যবহার করে
পুরো List তৈরি করে	প্রয়োজন অনুযায়ী Value দেয়
বেশি Memory লাগতে পারে	সাধারণত কম Memory লাগে
পুনরায় ব্যবহার করা যায়	একবার শেষ হলে শেষ"""

#practice
practice_number = (x for x in range(1, 51) if x % 5 == 0)
for n in practice_number:
    print(n)

#Generator send() Method

"""এতক্ষণ আমরা Generator থেকে Data নিয়েছি next() ব্যবহার করে।
এবার শিখব, Generator-এর মধ্যে বাইরে থেকে Data 
পাঠানো যায় কীভাবে।"""
#১. সাধারণ Generator
def my_generator():
    yield 10
    yield 20
    yield 30

numbers = my_generator()
print(next(numbers))
print(next(numbers))
print(next(numbers))

#২. এবার send() ব্যবহার করি
def my_generator():
    value = yield 10
    print(f"Received: {value}")
    yield 20

numbers = my_generator()

print(next(numbers))
print(numbers.send(100))

"""৪. next() বনাম send()
Method	কাজ
next()	Generator থেকে পরবর্তী Value নেয়
send(value)	Generator-এ Value পাঠায় এবং পরবর্তী Value নেয়

গুরুত্বপূর্ণ
প্রথমবার send() করার আগে Generator-কে next() 
দিয়ে শুরু করতে হয়। কারণ শুরু হওয়ার আগে কোনো 
yield-এ Value পাঠানোর জায়গা তৈরি হয়নি।"""

def student_generator():
    name = yield "Enter Student Name"
    print(f"Student Name: {name}")
    yield "Student Saved"

student = student_generator()

print(next(student))
print(student.send("Abedin"))