from abc import ABC, abstractmethod

class BankAccount(ABC):
    @abstractmethod
    def account_type(self):
        pass

    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
            self.__balance += amount

    def show_account_info(self):
        print(f"Account Number: {self.account_number}")
        print(f"Name: {self.name}")
        print(f"Balance: {self.__balance}")

    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance -= amount
        else:
            print("Insufficient balance")

class SavingsAccount(BankAccount):
    def account_type(self):
        print("This is a Savings Account")

class CurrentAccount(BankAccount):
    def account_type(self):
        print("This is a Current Account")

savings = SavingsAccount(1001, "Abedin", 200000)
savings.deposit(50000)
savings.show_account_info()
savings.account_type()

current = CurrentAccount(1002, "Rahim", 300000)
current.withdraw(100000)
current.show_account_info()
current.account_type()