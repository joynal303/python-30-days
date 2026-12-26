"""1. Sorting কী?
Sorting হলো Data-কে নির্দিষ্ট ক্রমে সাজানো।
Sorting দুইভাবে হতে পারে:
- Ascending Order: ছোট থেকে বড়।
- Descending Order: বড় থেকে ছোট।"""

#2. Bubble Sort কী?
"""Bubble Sort হলো এমন একটি Sorting Algorithm, যেখানে পাশাপাশি দুটি Element তুলনা করা হয়।
যদি বাম পাশের Element ডান পাশের Element-এর চেয়ে বড় হয়, তাহলে তাদের Position পরিবর্তন করা হয়।
এভাবে প্রতিবার বড় Element ধীরে ধীরে List-এর শেষ দিকে চলে যায়।"""

numbers = [5, 3, 8, 2]

for i in range(len(numbers)):
    for j in range(len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print(numbers)

"""নতুন দুটি বিষয়
- i → কত নম্বর Pass চলছে।
- j → পাশাপাশি কোন দুটি Element তুলনা হচ্ছে।"""

#এই লাইনটি খুব গুরুত্বপূর্ণ:
#numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
#এটিকে Python-এ Swapping বলে। অর্থাৎ দুটি Value-এর Position পরিবর্তন করা।
"""এবার একটি গুরুত্বপূর্ণ বিষয়: Time Complexity
Bubble Sort-এর সাধারণ Time Complexity হলো:
- Average Case: O(n²)
- Worst Case: O(n²)
- Best Case: O(n) (যদি কোনো Swap না হলে থামার ব্যবস্থা যোগ করি)"""

#1. Bubble Sort Function
def bubble_sort(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers

numbers = [7, 3, 5, 2]
result = bubble_sort(numbers)

print(result)

#2. Bubble Sort Optimization
"""একটি বিষয় চিন্তা করো।
যদি List আগে থেকেই Sorted থাকে:
numbers = [10, 20, 30, 40, 50]
তাহলে কি বারবার Pass চালানোর প্রয়োজন আছে?
না। কারণ কোনো Swap হচ্ছে না। প্রথম Pass-এই আমরা বুঝতে পারি যে List Sorted।
এজন্য swapped নামে একটি Variable ব্যবহার করব।"""

def bubble_sort(numbers):
    for i in range(len(numbers)):
        swapped = False

        for j in range(len(numbers) - i - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        if not swapped:
            break

    return numbers

numbers = [10, 20, 30, 40, 50]
print(bubble_sort(numbers))

"""swapped কীভাবে কাজ করে?
- শুরুতে swapped = False।
- কোনো Swap হলে swapped = True।
- পুরো Pass-এ কোনো Swap না হলে break দিয়ে Loop বন্ধ।
এতে আগে থেকেই Sorted List হলে অপ্রয়োজনীয় Pass চলে না।"""