"""আজ আমরা শিখব এমন কিছু Python feature, যেগুলো দিয়ে কম code লিখে বেশি কাজ করা যায়।"""

#Lesson 1: List Comprehension


"""প্রথমে সাধারণ Python code দেখি।
ধরো, ১ থেকে ৫ পর্যন্ত সংখ্যার একটি list তৈরি করতে চাই।"""
#সাধারণ পদ্ধতি:
numbers = []
for i in range(1, 6):
    numbers.append(i)
print(numbers)

#Advanced পদ্ধতি:
numbers = [i for i in range(1, 6)]
print(numbers)

#List Comprehension-এর Structure
#new_list = [expression for item in iterable]
"""expression → কী value তৈরি হবে।
item → প্রতিবার যে value পাওয়া যাবে।
iterable → যে collection বা sequence থেকে value আসবে।"""

#১ থেকে ১০ পর্যন্ত শুধু জোড় সংখ্যা বের করব।
even_numbers = [i for i in range(1, 11) if i % 2 == 0]
print(even_numbers)

odd_numbers = [i for i in range(1, 21) if i % 2 != 0]
print(even_numbers)

squares = [i*i for i in range(1, 11)]
print(squares)
#new_list = [expression for item in iterable]

squares = [i*i*i for i in range(1, 11)]
print(squares)

results = [
    "Even" if i % 2 == 0 else "Odd"
    for i in range(1, 11)
]
print(results)