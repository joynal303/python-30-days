"""Advanced OOP – Classmethod, Staticmethod, 
Property এবং Magic Methods"""

#Lesson 1: Classmethod
"""Python-এ সাধারণত Instance Method কোনো Object-এর Data নিয়ে কাজ করে।
কিন্তু classmethod সরাসরি Class-এর Data নিয়ে কাজ করতে পারে।
এটি তৈরি করতে @classmethod ব্যবহার করা হয়।"""

#২. সাধারণ Method বনাম Classmethod
class Student:
    school_name = "ABC School"

    def __init__(self, name):
        self.name = name

    def show_student(self):
        print(f"Student Name: {self.name}")

    @classmethod
    def show_school(cls):
        print(f"School Name: {cls.school_name}")

student1 = Student("Abedin")
student1.show_student()
Student.show_school()

#Practice
class BankAccount:
    bank_name = "Bangladesh Bank"

    def __init__(self, account_holder) -> None:
        self.account_holder = account_holder
    
    def show_account(self):
        print(f"Account Holder Name: {self.account_holder}")

    @classmethod
    def show_bank(cls):
        print(f"Bannk Name: {cls.bank_name}")
    
bank1 = BankAccount("Abedin")
bank1.show_account()
BankAccount.show_bank()

#৩. এবার Static Method Practice
#1. @staticmethod কী?
"""Class-এর ভেতরে এমন method তৈরি করতে @staticmethod ব্যবহার করি, 
যেটির কাজ করার জন্য self বা cls—কোনোটিই প্রয়োজন হয় না।"""

class Student:
    @staticmethod
    def is_adult(age):
        return age >= 18

print(Student.is_adult(20))
print(Student.is_adult(15))

"""2. কীভাবে কাজ করছে?
1. Student class তৈরি হলো।
2. @staticmethod দিয়ে is_adult() method তৈরি হলো।
3. Student.is_adult(20) কল করলে age = 20 হয়।
4. 20 >= 18 যাচাই করে True return করে।
3. তিন ধরনের Method-এর পার্থক্য
Method	প্রথম Parameter	কাজ
Instance Method	self	Object-এর data নিয়ে কাজ
Class Method	cls	Class-এর data নিয়ে কাজ
Static Method	কিছুই নয়	সাধারণ utility/helper কাজ"""


class BankAccount:
    bank_name = "Bangladesh Bank"

    def __init__(self, account_holder) -> None:
        self.account_holder = account_holder
    
    def show_account(self):
        print(f"Account Holder Name: {self.account_holder}")

    @classmethod
    def show_bank(cls):
        print(f"Bannk Name: {cls.bank_name}")
    
    @staticmethod
    def calculate_fee(amount):
        return amount * 0.02

bank1 = BankAccount("Abedin")
bank1.show_account()
BankAccount.show_bank()
print(BankAccount.calculate_fee(1000))

#4Lesson: @property, এখানে শিখব কীভাবে method-কে attribute-এর মতো ব্যবহার করা যায়।
#1. @property কী?

"""@property ব্যবহার করে একটি method-কে attribute-এর মতো ব্যবহার করা যায়।
সাধারণভাবে method call করতে () ব্যবহার করি: account.get_balance()
কিন্তু @property ব্যবহার করলে লিখতে পারি: account.balance"""

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

account = BankAccount(5000)
print(account.balance)

"""
3. কীভাবে কাজ করে?
1. account = BankAccount(5000) একটি object তৈরি করে।
2. self._balance = balance-এ 5000 সংরক্ষণ হয়।
3. account.balance লিখলে Python balance() method চালায়।
4. Method self._balance return করে।
5. Output আসে 5000।
মনে রাখবে: এখানে balance method হলেও () দিয়ে call করতে হয় না।"""
#4. এবার @property-এর আরেকটি সুবিধা: Setter
#@property দিয়ে শুধু value পড়া নয়, value পরিবর্তনও নিয়ন্ত্রণ করা যায়।

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self._balance = amount
        else:
            print("Invalid Balance")

account = BankAccount(5000)

print(account.balance)

account.balance = 8000
print(account.balance)

account.balance = -1000
#এখানে account.balance = 8000 লিখলে @balance.setter method কাজ করে।


#practice
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self._balance = amount
        else:
            print("Invalid Balance")

account = BankAccount(20000)
print(account.balance)

account.balance = 15000
print(account.balance)

account.balance = -1000
print(account.balance)