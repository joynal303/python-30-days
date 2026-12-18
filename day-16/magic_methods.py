#1. Magic Methods কী?
"""Python-এর কিছু বিশেষ method আছে, যেগুলোর নামের 
শুরু এবং শেষে double underscore (__) থাকে।
যেমন:
- __init__()
- __str__()
- __len__()
- __eq__()
এগুলোকে Magic Methods বা Dunder Methods বলা হয়।"""

#2. প্রথম Magic Method: __str__()
#সাধারণত কোনো Object সরাসরি print করলে এমন output পাওয়া যায়:
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Abedin", 28)
print(student1)
#Output দেখতে এমন হবে:
#<__main__.Student object at 0x...>
#এটি Object-এর memory representation দেখায়।
#এজন্য __str__() ব্যবহার করি।
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student Name: {self.name}, Age: {self.age}"

student1 = Student("Abedin", 28)
print(student1)

#4. কীভাবে কাজ করে? print(student1)
#Python internally student1 Object-এর __str__() method চালায়।
#print(student1)
#অনেকটা এর সমান: print(student1.__str__())
#__str__() একটি String return করে। সেই String-ই print হয়।

#practice
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def __str__(self):
        return f"Account Holder: {self.account_holder}\nBalance: {self.balance}"

account1 = BankAccount("Abedin", 300000)
print(account1)


#Magic Method: __len__(), এটি দিয়ে নিজের তৈরি Object-এর length নির্ধারণ করা যায়।

class Team:
    def __init__(self, players):
        self.players = players

    def __len__(self):
        return len(self.players)

team1 = Team(["Abedin", "Rahim", "Jamal"])
print(len(team1))

#practice
class StudentGroupe:
    def __init__(self, student) -> None:
        self.student = student

    def __len__(self):
        return len(self.student)

student2 = StudentGroupe(["Abedin", "Rahim", "Jamal", "Kamal"])
print(len(student2))

#এবার __eq__() Practice, __eq__() দিয়ে দুটি Object তুলনা করবে।

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def __eq__(self, other):
        return self.account_holder == other.account_holder and self.balance == other.balance

account1 = BankAccount("Abedin", 50000)
account2 = BankAccount("Abedin", 50000)
account3 = BankAccount("Rahim", 30000)

print(account1 == account2)
print(account1 == account3)