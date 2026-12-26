#1. Iterable কী?
"""যে Object-এর মধ্যে একাধিক Element থাকে এবং 
যেটির উপর Loop চালানো যায়, তাকে Iterable বলে।"""

numbers = [10, 20, 30, 40]

for number in numbers:
    print(number)

"""এখানে:
- List হলো Iterable।
- String, Tuple, Set, Dictionary-ও Iterable।"""

#2. Iterator কী?
"""Iterator হলো এমন একটি Object, 
যেটি একবারে একটি করে Value প্রদান করে।
Python-এ iter() দিয়ে Iterator তৈরি করা যায়।"""

numbers = [10, 20, 30, 40]
my_iterator = iter(numbers)
print(my_iterator)
#এখন my_iterator একটি Iterator Object।

#3. next() কীভাবে কাজ করে?
#next() Iterator থেকে পরবর্তী Value বের করে।
numbers = [10, 20, 30, 40]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
#প্রতিবার next() চালালে Iterator পরবর্তী Value দেয়।

#4. সব Value শেষ হলে কী হয়?
numbers = [10, 20]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
#তৃতীয় next() চালালে Python Error দেবে:
#StopIteration, কারণ Iterator-এর আর কোনো Value বাকি নেই।

#5. for Loop-এর সঙ্গে সম্পর্ক
#তুমি এতদিন লিখেছ:
numbers = [10, 20, 30]

for number in numbers:
    print(number)

#কিন্তু Python ভিতরে অনেকটা এভাবে কাজ করে:
numbers = [10, 20, 30]

my_iterator = iter(numbers)

while True:
    try:
        number = next(my_iterator)
        print(number)
    except StopIteration:
        break
#অর্থাৎ for Loop নিজেই iter(), next() এবং StopIteration পরিচালনা করে।
"""এবার নতুন বিষয়: Iterable বনাম Iterator
Iterable	Iterator
Loop চালানো যায়	একবারে একটি Value দেয়
iter() দিয়ে Iterator তৈরি হয়	next() দিয়ে Value পাওয়া যায়
উদাহরণ: List, Tuple, String	উদাহরণ: iter(list)"""

#এবার Advanced Iterator: __iter__() এবং __next__()

"""এবার Advanced Iterator: __iter__() এবং __next__()
এখন আমরা নিজের হাতে একটি Iterator Class তৈরি করব।

Python-এ Iterator তৈরি করতে দুটি Special Method ব্যবহার হয়:
1. __iter__() → Iterator Object Return করে।
2. __next__() → পরবর্তী Value Return করে।
পরবর্তী Lesson-এ আমরা একটি Custom Iterator তৈরি করব, যেখানে 1 থেকে 5 পর্যন্ত সংখ্যা একে একে পাওয়া যাবে।"""

"""আগে দুটি method বুঝি:
1. __iter__() — Iterator object return করে।
2. __next__() — একবারে একটি করে value return করে। সব value শেষ হলে StopIteration দেয়।"""

class CountUp:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            number = self.current
            self.current += 1
            return number
        raise StopIteration

counter = CountUp(5)

for number in counter:
    print(number)

"""for loop class-এর বাইরে থাকলেও সমস্যা নেই। 
কারণ Python জানে, কোনো object-এর মধ্যে __iter__() 
এবং __next__() থাকলে সেটিকে Iterator হিসেবে ব্যবহার করা যায়।"""

"""Day 20: Custom Iterator — Manual Execution
এবার for loop ব্যবহার না করে নিজের হাতে iter() এবং next() চালাব।
আগের CountUp class-টাই ব্যবহার করব।"""
counter = CountUp(3)

my_iterator = iter(counter)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))

#২. কীভাবে কাজ করছে?
"""iter(counter)	__iter__() call
next(my_iterator)	__next__() call
দ্বিতীয় next()	পরবর্তী value
তৃতীয় next()	পরবর্তী value
print(next(my_iterator))
তাহলে StopIteration error হবে। 
কারণ ১, ২, ৩ ইতিমধ্যে শেষ হয়েছে।"""

"""Day 20: Iterator vs Generator
Python-এ Iterator এবং Generator 
দুটোই একবারে একটি করে value সরবরাহ করে। 
তবে এদের তৈরি করার পদ্ধতি আলাদা।"""

#১. Iterator
"""Iterator তৈরি করতে আমরা __iter__() 
এবং __next__() ব্যবহার করতে পারি।"""

class CountUp:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= self.limit:
            number = self.current
            self.current += 1
            return number
        raise StopIteration

counter = CountUp(3)

for number in counter:
    print(number)

#২. Generator, Generator তৈরি করতে সাধারণত yield ব্যবহার করি।
def count_up(limit):
    current = 1
    while current <= limit:
        yield current
        current += 1

counter = count_up(3)

for number in counter:
    print(number)

#দুটির Output একই:
"""৩. মূল পার্থক্য
বিষয়	Iterator	Generator
তৈরি	Class বা iter()	Function + yield
__iter__()	নিজে implement করতে হয়	Automatically
__next__()	নিজে implement করতে হয়	Automatically
StopIteration	নিজে handle করতে হয়	Automatically
কোড	তুলনামূলক বেশি	তুলনামূলক কম
৪. বাস্তবে কখন ব্যবহার হয়?
- Iterator: যখন নিজের মতো করে iteration-এর আচরণ নিয়ন্ত্রণ করতে চাই।
- Generator: যখন সহজে বড় ডেটা একবারে একটি করে process করতে চাই।
যেমন, ১০ লাখ রেকর্ডের ডেটা একসঙ্গে memory-তে না রেখে একটির পর একটি process করা।"""
