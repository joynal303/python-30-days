#1. Binary Search কী?

"""Binary Search হলো এমন একটি Searching Algorithm, যা প্রতিবার List-কে 
দুই ভাগে ভাগ করে Target খুঁজে বের করে।
এটি Linear Search-এর তুলনায় অনেক দ্রুত।
শর্ত: List অবশ্যই Sorted হতে হবে (ছোট থেকে বড় অথবা বড় থেকে ছোট)।"""

def binary_search(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

result = binary_search(numbers, 70)

print(result)

"""4. তিনটি গুরুত্বপূর্ণ Variable
- left → Search-এর শুরু Index।
- right → Search-এর শেষ Index।
- mid → মাঝের Index।
// 2 ব্যবহার করা হয়েছে Integer Division-এর জন্য।"""

