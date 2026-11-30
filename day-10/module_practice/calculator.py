def add( a, b):
    return a+b

def sub( a, b):
    return a-b


#Module-এর ভিতরের variable ব্যবহার
name = "Calculator"

#এবার আমরা একই module-এ একটা class রাখব।
class Calculator:
    def multiply(self, a, b):
        return a*b