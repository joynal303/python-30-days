#Lesson 3 — Lambda Function
#Lambda হলো ছোট anonymous function, অর্থাৎ নাম ছাড়া function।

def square(x):
    return x * x
print(square(5))
#একই কাজ Lambda দিয়ে:
square = lambda x: x * x
print(square(5))

#Lambda Structure, lambda arguments: expression

sum = lambda a, b: a + b
print (sum(3, 4))

find_max = lambda a, b: a if a > b else b
print(find_max(15, 25))