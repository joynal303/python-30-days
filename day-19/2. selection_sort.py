#1. Selection Sort কী?
"""Selection Sort হলো এমন একটি Sorting Algorithm, যেখানে প্রতিবার Unsorted অংশ থেকে সবচেয়ে ছোট Element খুঁজে বের করে সেটিকে সামনে নিয়ে আসা হয়।

সহজভাবে:
- প্রথমে সবচেয়ে ছোট সংখ্যা খুঁজবে।
- সেটিকে প্রথম Position-এ রাখবে।
- এরপর বাকি সংখ্যাগুলোর মধ্যে সবচেয়ে ছোটটি খুঁজবে।
- সেটিকে দ্বিতীয় Position-এ রাখবে।
- এভাবে চলতে থাকবে।"""

numbers = [50, 20, 40, 10, 30]

for i in range(len(numbers)):
    min_index = i

    for j in range(i + 1, len(numbers)):
        if numbers[j] < numbers[min_index]:
            min_index = j

    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

print(numbers)

"""4. গুরুত্বপূর্ণ Variables
- i → যে Position-এ ছোট Element বসবে।
- j → বাকি Element-গুলো পরীক্ষা করবে।
- min_index → সবচেয়ে ছোট Element-এর Index ধরে রাখবে।
min_index = i
প্রতিটি Pass-এর শুরুতে ধরে নেওয়া হয়, বর্তমান Position-এর Element-ই 
সবচেয়ে ছোট। পরে আরও ছোট Element পেলে min_index পরিবর্তন হয়।"""

"""Selection Sort Recap
- প্রতিবার সবচেয়ে ছোট Element খুঁজে বের করে।
- min_index দিয়ে তার Index ধরে রাখে।
- Swap করে সঠিক Position-এ বসায়।
- Time Complexity: O(n²)।"""