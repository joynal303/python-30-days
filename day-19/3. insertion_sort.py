#1. Insertion Sort কী?

"""Insertion Sort হলো এমন একটি Sorting Algorithm, 
যেখানে প্রতিটি নতুন Element-কে আগের Sorted অংশের 
মধ্যে তার সঠিক Position-এ বসানো হয়।

বাস্তব উদাহরণ: হাতে কয়েকটি তাস আছে। তুমি একটির পর একটি তাস নিয়ে 
আগের তাসগুলোর সঙ্গে তুলনা করে সঠিক জায়গায় বসাচ্ছ।
"""
numbers = [5, 3, 4, 1]

for i in range(1, len(numbers)):
    key = numbers[i]
    j = i - 1

    while j >= 0 and numbers[j] > key:
        numbers[j + 1] = numbers[j]
        j -= 1

    numbers[j + 1] = key

print(numbers)

"""4. গুরুত্বপূর্ণ Variables
- i → নতুন Element-এর Index।
- key → যে Element-টি সঠিক জায়গায় বসাব।
- j → আগের Sorted অংশের Element পরীক্ষা করবে।
এটি বড় Element-কে এক ঘর ডানদিকে সরিয়ে দেয়, যাতে 
key-এর জন্য জায়গা তৈরি হয়।
numbers[j + 1] = numbers[j]
টি বড় Element-কে এক ঘর ডানদিকে সরিয়ে দেয়, 
যাতে key-এর জন্য জায়গা তৈরি হয়।
"""

"""তিনটি Sorting Algorithm তুলনা
Algorithm	মূল পদ্ধতি	Average Time
Bubble Sort	পাশাপাশি Swap	O(n²)
Selection Sort	সবচেয়ে ছোটটি সামনে আনা	O(n²)
Insertion Sort	সঠিক Position-এ বসানো	O(n²)
একটি গুরুত্বপূর্ণ বিষয়: Insertion Sort প্রায় Sorted List-এর
ক্ষেত্রে বেশ কার্যকর। এর Best Case O(n)।"""

