#আগের Decorator Code-টি দেখি:
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before Function")
        result = func(*args, **kwargs)
        print("After Function")
        return result
    return wrapper

@my_decorator
def add(a, b):
    """This function adds two numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)

#তুমি হয়তো আশা করবে:
#add
#This function adds two numbers.

#কিন্তু Output হবে:
#wrapper
#None
"""কারণ Decorator ব্যবহারের পর add 
নামটি Wrapper Function-কে নির্দেশ করছে। 
তাই Python Function-এর নাম হিসেবে wrapper দেখাচ্ছে।"""

#২. সমাধান: functools.wraps
"""Python-এর functools Module-এর 
wraps ব্যবহার করে এই সমস্যা সমাধান করা যায়।"""
from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Before Function")
        result = func(*args, **kwargs)
        print("After Function")
        return result
    return wrapper

@my_decorator
def add(a, b):
    """This function adds two numbers."""
    return a + b

print(add.__name__)
print(add.__doc__)

""""৩. @wraps(func) কী কাজ করে?
- Original Function-এর নাম সংরক্ষণ করে।
- Original Function-এর Documentation সংরক্ষণ করে।
- Function-এর পরিচিতি ও Metadata সংরক্ষণে সাহায্য করে।
মনে রাখবে
@wraps(func) 
হলো Decorator-এর ভেতরে আরেকটি Decorator। 
এটি Wrapper-কে Original Function-এর পরিচয় ধরে রাখতে সাহায্য করে।"""