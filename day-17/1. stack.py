#Lesson 1: Stack কী?
"""Stack হলো এমন একটি Data Structure, 
যেখানে সর্বশেষে যে Data প্রবেশ করে, সেটি সবার আগে বের হয়।

একে বলে LIFO (Last In, First Out)।"""

"""ধরো, তিনটি প্লেট রাখলে:
1. Plate A
2. Plate B
3. Plate C
এখন প্রথমে বের হবে Plate C, তারপর B, সবশেষে A।"""

#Python দিয়ে Stack তৈরি, Python List ব্যবহার করেই Stack তৈরি করতে পারি।

stack = []

stack.append("Plate A")
stack.append("Plate B")
stack.append("Plate C")

print(stack)

removed_item = stack.pop()
print("Removed:", removed_item)
print("Remaining:", stack)

"""দুটি গুরুত্বপূর্ণ Method
Method	কাজ
append()	Stack-এ নতুন Data যোগ করে
pop()	সর্বশেষ Data বের করে"""

"""Lesson 2: Stack-এর বাস্তব ব্যবহার
Stack ব্যবহার হয়:
- Browser-এর Back Button
- Undo/Redo System
- Function Call Stack
- Expression Evaluation
- DFS (Depth First Search)"""


"""এবার একটি গুরুত্বপূর্ণ বিষয়: Stack-এর Top দেখা
pop() ব্যবহার করলে Data বের হয়ে যায়। কিন্তু শুধু 
সর্বশেষ Data দেখতে চাইলে কী করব?"""

stack = [10, 20, 30]

print(stack[-1])
print(stack)

"""30
[10, 20, 30]"""

"""এবার Stack-এর একটি গুরুত্বপূর্ণ বিষয়: Empty Stack
যদি Stack খালি থাকে:
stack = []
print(stack.pop())
তাহলে Python IndexError দেবে।
তাই নিরাপদভাবে লিখতে পারি:"""

stack = []

if stack:
    print(stack.pop())
else:
    print("Stack is Empty")

#practice
stack = []

stack.append("Python")
stack.append("Django")
stack.append("Machine Learning")

print(stack)
remove_data = stack.pop()
print(stack[-1])
print(stack)