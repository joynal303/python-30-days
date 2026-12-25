#1. Linear Search কী?
#Linear Search হলো এমন একটি পদ্ধতি, যেখানে একটি List-এর প্রতিটি Element একে একে পরীক্ষা করে আমরা নির্দিষ্ট কোনো Value খুঁজি।
#ধরো, আমাদের কাছে এই List আছে:
#numbers = [10, 25, 30, 45, 50]

"""আমরা 45 খুঁজতে চাই।

Python একে একে পরীক্ষা করবে:
1. 10 == 45? না।
2. 25 == 45? না।
3. 30 == 45? না।
4. 45 == 45? হ্যাঁ! পেয়ে গেছি।"""

numbers  = [10, 20, 30, 45, 50]
target = 45

for index in range(len(numbers)):
    if numbers[index] == target:
       print(f"Number Found at Index: {index}")
       break

#এবার Linear Search-কে Function বানাই
def linear_search(numbers, target):
    for index in range(len(numbers)):
        if numbers[index] == target:
            return index
    return -1

numbers = [10, 20, 30, 40, 50]

result = linear_search(numbers, 40)

if result != -1:
    print(f"Found at Index: {result}")
else:
    print("Number Not Found")

"""- return index → Value পাওয়া গেলে তার Index ফেরত দেয়।
- return -1 → Value না পাওয়া গেলে -1 ফেরত দেয়।"""

"""এবার একটি গুরুত্বপূর্ণ বিষয়
Linear Search-এর Time Complexity হলো O(n)।
অর্থাৎ, List-এ যত বেশি Element থাকবে, Worst Case-এ তত বেশি Element পরীক্ষা করতে হবে।"""

