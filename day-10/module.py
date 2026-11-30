#একটা বড় Python program-কে ছোট ছোট reusable file/module-এ ভাগ করা।
#এটা খুব গুরুত্বপূর্ণ, কারণ real-world project-এ সাধারণত সব code এক ফাইলে রাখা হয় না।

#1️⃣ Module কী? ধরো তোমার একটা file আছে:
#calculator.py

"""def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

এখন অন্য Python file থেকে এগুলো ব্যবহার করতে পারবে।

main.py
calculator.py

import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))

15
5

calculator.py → module
main.py → module-টি ব্যবহার করছে
import calculator → calculator module-কে program-এ আনা"""