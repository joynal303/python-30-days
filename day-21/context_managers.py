#১. Context Manager কেন প্রয়োজন?
"""জ শিখব Python-এ কীভাবে কোনো Resource 
নিরাপদে ব্যবহার ও বন্ধ করতে হয়।
ধরো, তুমি একটি File খুললে:
"""
file = open("student.txt", "w")
file.write("Abedin")
file.close()

"""এখানে তিনটি কাজ হচ্ছে:
1. File Open করা।
2. File-এর মধ্যে Data লেখা।
3. File Close করা।
কিন্তু সমস্যা হলো, মাঝখানে কোনো Error 
হলে file.close() execute নাও হতে পারে।
ফলে File খোলা থেকে যেতে পারে।"""

#২. সমাধান: with statement
"""Python-এ with ব্যবহার করলে কাজ শেষ হওয়ার পর 
File automatically close হয়ে যায়।"""

with open("student.txt", "w") as file:
    file.write("Abedin")
print("File Operation Completed")

"""এখানে:
- with → Context Manager ব্যবহার করে।
- open() → File Open করে।
- as file → File Object-কে file নামে রাখে।
- write() → Data লেখে।
- Block শেষ হলে → File automatically close হয়।"""

#৩. কীভাবে বুঝবে File বন্ধ হয়েছে?
with open("student.txt", "w") as file:
    file.write("Abedin")
print(file.closed)

#True, অর্থাৎ File বন্ধ হয়ে গেছে।

"""৪. বাস্তবে কোথায় ব্যবহার হয়?
- File Handling
- Database Connection
- Network Connection
- Lock Management
- Temporary Resources"""

#Day 21: Context Manager-এর ভিতরের কাজ
"""আগে আমরা with ব্যবহার করেছি। এবার বুঝব Python ভিতরে কীভাবে কাজ করে।
Context Manager মূলত দুটি Magic Method ব্যবহার করে:
1. __enter__() — with block শুরু হওয়ার সময় চলে।
2. __exit__() — with block শেষ হওয়ার সময় চলে, এমনকি Exception হলেও।"""

class MyContext:
    def __enter__(self):
        print("Entering Context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting Context")

with MyContext() as context:
    print("Inside Context")

"""Entering Context
Inside Context
Exiting Context"""

#৩. __enter__() কী return করে?
def __enter__(self):
    print("Entering Context")
    return self
"""এখানে return self করার কারণে:
with MyContext() as context:
ontext variable-এর মধ্যে Context Manager-এর object-টি পাওয়া যায়।"""

"""৪. __exit__() কেন গুরুত্বপূর্ণ?
ধরো, with block-এর ভিতরে Error হলো। তারপরও Python __exit__() চালাবে।

এই কারণে Resource Cleanup করা যায়, যেমন:
- File বন্ধ করা।
- Database Connection বন্ধ করা।
- Lock Release করা।"""

#Practice Question
class Test:
    def __enter__(self):
        print("Start")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("End")

with Test():
    print("Working")

#__exit__()-এর তিনটি Parameter:
#def __exit__(self, exc_type, exc_value, traceback):

"""Parameter	কাজ
exc_type	কোন ধরনের Error হয়েছে
exc_value	Error-এর বিস্তারিত Message
traceback	কোথায় Error হয়েছে তার তথ্য
Error না হলে তিনটিই None থাকে।
Error হলে এগুলোতে Exception-এর তথ্য পাওয়া যায়।"""

"""খুব ভালো প্রশ্ন। তুমি আগে থেকেই try, except এবং Exception Handling শিখেছ। তাহলে আবার __exit__() দিয়ে Error ধরার প্রয়োজন কেন?

আসলে দুটির উদ্দেশ্য কিছুটা আলাদা।
১. try-except বনাম Context Manager
try-except কী করে?

আমরা যখন কোনো Operation-এর Error নিজের মতো করে Handle করতে চাই, তখন try-except ব্যবহার করি।
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")


Output:
Cannot divide by zero


Context Manager-এর __exit__() কী করে?

এটির প্রধান কাজ হলো Resource Cleanup করা। যেমন:
- File বন্ধ করা।
- Database Connection বন্ধ করা।
- Lock Release করা।
তবে __exit__()-এর মাধ্যমে Exception-এর তথ্যও পাওয়া যায়।
২. বাস্তব উদাহরণ
ধরো, তুমি Database Connection তৈরি করলে। কাজের মাঝখানে Error হলো।

তখন তোমার দুটি কাজ:
1. Connection বন্ধ করা।
2. Error হলে কী করতে হবে তা নির্ধারণ করা।
Context Manager এই কাজগুলো পরিচালনা করতে পারে।"""

#৩. দুটো একসঙ্গে ব্যবহার
class DatabaseConnection:
    def __enter__(self):
        print("Database Connected")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Database Connection Closed")

        if exc_type is not None:
            print(f"Error Type: {exc_type.__name__}")
            print(f"Error Message: {exc_value}")

        return False

with DatabaseConnection() as db:
    print("Saving Data...")
    result = 10 / 0

"""Database Connected
Saving Data...
Database Connection Closed
Error Type: ZeroDivisionError
Error Message: division by zero"""

"""এরপর Exception আবার বাইরে propagate করবে, তাই ZeroDivisionError দেখা যাবে।

এখানে return False মানে Exception suppress করা হবে না।
৪. তাহলে কোনটি কখন ব্যবহার করব?
বিষয়	try-except	Context Manager
Error Handle	হ্যাঁ	Exception তথ্য পায়
Resource Cleanup	নিজে লিখতে হয়	__exit__() দিয়ে করা যায়
File Close	নিজে করতে হয়	স্বয়ংক্রিয়ভাবে হয়
Database Close	নিজে করতে হয়	Context Manager দিয়ে করা যায়
একটি গুরুত্বপূর্ণ কথা: try-except এবং Context Manager একে অপরের বিকল্প নয়। প্রয়োজনে দুটো একসঙ্গেও ব্যবহার করা যায়।"""

#Practice: __exit__() দিয়ে Error শনাক্ত করা

class MyContext:
    def __enter__(self):
        print("Context Started")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is not None:
            print(f"Error: {exc_type.__name__}")
            print(f"Message: {exc_value}")
        else:
            print("No Error")

        print("Context Closed")
        return False

with MyContext():
    print("Working...")
    result = 10 / 0


#Day 21: Custom Context Manager তৈরি

"""বার আমরা নিজের হাতে Context Manager তৈরি করব।
আমাদের লক্ষ্য: এমন একটি Class তৈরি করা, যেটি File Open 
করবে এবং কাজ শেষে Automatically Close করবে।"""

class FileManager:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        print("Opening File...")
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        print("Closing File...")
        self.file.close()
        return False

with FileManager("student.txt", "w") as file:
    file.write("Name: Abedin\n")
    file.write("Department: CSE\n")

print("File Operation Completed")

"""Opening File...
Closing File...
File Operation Completed"""

#student.txt ফাইলে লেখা থাকবে:
"""Name: Abedin
Department: CSE"""

#Step 1: Object তৈরি, FileManager("student.txt", "w")
#এখানে __init__() filename এবং mode সংরক্ষণ করে।
#Step 2: Context শুরু
def __enter__(self):
    self.file = open(self.filename, self.mode)
    return self.file

#File Open হয় এবং File Object return করে।
#Step 3: File-এ Data লেখা
with FileManager("student.txt", "w") as file:
    file.write("Name: Abedin\n")

#এখানে file হলো __enter__() থেকে পাওয়া File Object।
#Step 4: Context শেষ
def __exit__(self, exc_type, exc_value, traceback):
    self.file.close()
#File Automatically Close হয়।


#Context Manager: contextlib Module
"""Python-এ প্রতিবার নিজের Class তৈরি করে __enter__() ও __exit__() লিখতে হয় না। সহজ উপায়ও আছে।
Python-এর contextlib Module দিয়ে Function-কে Context Manager বানানো যায়।
১. @contextmanager কী
এটি একটি Decorator। এর সাহায্যে সাধারণ Generator Function-কে Context Manager-এ রূপান্তর করা যায়।"""

from contextlib import contextmanager

@contextmanager
def my_context():
    print("Context Started")
    yield
    print("Context Finished")

with my_context():
    print("Working...")

"""Context Started
Working...
Context Finished"""

#৪. বাস্তবে File Management
from contextlib import contextmanager

@contextmanager
def open_file(filename, mode):
    file = open(filename, mode)
    try:
        yield file
    finally:
        file.close()

with open_file("student.txt", "w") as file:
    file.write("Abedin")

#এখানে finally নিশ্চিত করে যে কাজের সময় Exception হলেও File Close করার চেষ্টা হবে।

#Day 21: Context Managers — পরবর্তী বিষয়
#এখন আমরা contextlib.suppress() শিখব। এটি নির্দিষ্ট কিছু Exception উপেক্ষা করতে সাহায্য করে।

from contextlib import suppress

with suppress(FileNotFoundError):
    with open("unknown.txt", "r") as file:
        print(file.read())

print("Program Continues")

"""এখানে unknown.txt না থাকলে FileNotFoundError উপেক্ষা হবে এবং Program চলতে থাকবে।
মনে রাখবে: এটি শুধু নির্দিষ্ট Exception উপেক্ষা করে। সব ধরনের Error উপেক্ষা করা উচিত নয়।"""

#Day 21: contextlib.suppress() — বিস্তারিত
#আগের উদাহরণে দেখেছি, suppress() নির্দিষ্ট Exception হলে সেটি উপেক্ষা করে।
#১. try-except দিয়ে একই কাজ\

try:
    file = open("unknown.txt", "r")
    print(file.read())
    file.close()
except FileNotFoundError:
    pass

print("Program Continues")

#এখানে pass মানে কোনো কাজ না করে পরবর্তী লাইনে চলে যাওয়া।

#২. suppress() দিয়ে একই কাজ
from contextlib import suppress

with suppress(FileNotFoundError):
    with open("unknown.txt", "r") as file:
        print(file.read())

print("Program Continues")
#Program Continues
"""৩. কখন ব্যবহার করব?
ধরো, কোনো Temporary File Delete করতে হবে। কিন্তু File আগে থেকেই না থাকলে সেটি নিয়ে চিন্তা করতে চাই না।"""

from contextlib import suppress
import os

with suppress(FileNotFoundError):
    os.remove("temp.txt")

print("Cleanup Completed")

"""এখানে:
- File থাকলে Delete হবে।
- File না থাকলে FileNotFoundError উপেক্ষা হবে।
- অন্য কোনো Exception হলে সেটি উপেক্ষা হবে না।"""

"""৪. গুরুত্বপূর্ণ পার্থক্য
বিষয়	try-except	suppress()
নির্দিষ্ট Error উপেক্ষা	হ্যাঁ	হ্যাঁ
Error Message দেখানো	সম্ভব	না
অতিরিক্ত Logic	সম্ভব	না
ছোট Cleanup Operation	ব্যবহার করা যায়	খুব সুবিধাজনক"""

"""Day 21: contextlib.closing()
আগে আমরা দেখেছি, with ব্যবহার করে File Automatically Close করা যায়।

কিন্তু কিছু Object-এর মধ্যে close() method থাকলেও তারা সরাসরি Context Manager হিসেবে কাজ করে না।

এক্ষেত্রে contextlib.closing() ব্যবহার করতে পারি।
১. উদাহরণ
from contextlib import closing

class MyResource:
    def start(self):
        print("Resource Started")

    def close(self):
        print("Resource Closed")

with closing(MyResource()) as resource:
    resource.start()
    print("Working...")


Output:
Resource Started
Working...
Resource Closed


২. কীভাবে কাজ করে?
- closing() Object গ্রহণ করে।
- with Block শুরু হলে Object-টি পাওয়া যায়।
- Block-এর ভিতরে কাজ সম্পন্ন হয়।
- Block শেষ হলে Automatically close() call হয়।
৩. বাস্তবে কোথায় ব্যবহার হয়?
যেসব Resource-এর close() method আছে কিন্তু নিজস্ব Context Manager Support নেই, সেগুলো নিরাপদে বন্ধ করতে এটি কাজে লাগে।

যেমন: কিছু Network Resource বা Third-party Library Object।
গুরুত্বপূর্ণ পার্থক্য
Method	কাজ
with open()	File Open ও Close
@contextmanager	Function দিয়ে Context Manager তৈরি
suppress()	নির্দিষ্ট Exception উপেক্ষা
closing()	Object-এর close() Automatically call
পরবর্তী বিষয়: একসঙ্গে একাধিক Context Manager ব্যবহার করা এবং with statement-এর একাধিক Resource পরিচালনা।"""

"""Multiple Context Managers
Python-এ একই with statement-এর মধ্যে একাধিক Resource ব্যবহার করা যায়।
১. উদাহরণ
ধরো, একটি File থেকে Data পড়ব এবং অন্য File-এ লিখব।
with open("student.txt", "r") as source:
    with open("backup.txt", "w") as destination:
        destination.write(source.read())


এটি আরও সংক্ষেপে লেখা যায়:
with open("student.txt", "r") as source, open("backup.txt", "w") as destination:
    destination.write(source.read())


দুই ক্ষেত্রেই কাজ একই।
- source → প্রথম File থেকে Data পড়বে।
- destination → দ্বিতীয় File-এ Data লিখবে।
- কাজ শেষ হলে দুটি File-ই Automatically Close হবে।
২. বাস্তবে কোথায় কাজে লাগবে?
আমাদের PetCare Project-এ:
- একটি File থেকে Patient Data পড়া।
- অন্য File-এ Backup রাখা।
- Database Connection এবং File একসঙ্গে ব্যবহার করা।
Day 21 Completed
আজ আমরা শিখেছি:
1. with statement
2. __enter__() ও __exit__()
3. Custom Context Manager
4. @contextmanager
5. contextlib.suppress()
6. contextlib.closing()
7. Multiple Context Managers"""


