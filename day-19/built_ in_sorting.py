"""এবার শিখব Python-এর Built-in Sorting:
- sort()
- sorted()
- reverse=True
- key parameter
- Custom Sorting
এগুলো বাস্তব Python Project-এ খুব কাজে লাগবে।

চলো, এবার শিখি Python Built-in Sorting: sort() এবং sorted()।

বাস্তব Python Project-এ সাধারণত নিজে Bubble Sort বা Selection Sort 
লেখার পরিবর্তে Python-এর Built-in Sorting ব্যবহার করা হয়।"""

#1. sort() Method
#sort() সরাসরি Original List পরিবর্তন করে।
numbers = [50, 20, 40, 10, 30]
numbers.sort()
print(numbers)
#[10, 20, 30, 40, 50], এখানে Original List-ই Sorted হয়ে গেছে।

#2. sorted() Function
"""sorted() Original List পরিবর্তন করে না। 
এটি একটি নতুন Sorted List Return করে।"""
numbers = [50, 20, 40, 10, 30]
result = sorted(numbers)
print("Original:", numbers)
print("Sorted:", result)

#Original: [50, 20, 40, 10, 30]
#Sorted: [10, 20, 30, 40, 50]

#3. Ascending এবং Descending Order
#দুই ক্ষেত্রেই reverse=True ব্যবহার করে বড় থেকে ছোট সাজানো যায়।
numbers = [50, 20, 40, 10, 30]
numbers.sort(reverse=True)
print(numbers)

#4. key Parameter, এটি খুব গুরুত্বপূর্ণ। key দিয়ে কোন নিয়মে Sorting হবে তা নির্ধারণ করা যায়।
students = ["Rahim", "Abedin", "Jamal", "Karim"]
students.sort()
print(students)
#['Abedin', 'Jamal', 'Karim', 'Rahim']

#আবার নামের দৈর্ঘ্য অনুযায়ী সাজাতে চাইলে:
students = ["Rahim", "Abedin", "Jamal", "Karim"]
students.sort(key=len)
print(students)
#['Jamal', 'Rahim', 'Karim', 'Abedin'] 

"""5. sort() বনাম sorted()
বিষয়	sort()	sorted()
Type	List Method	Built-in Function
Original List	পরিবর্তন করে	পরিবর্তন করে না
Return	None	নতুন Sorted List
অন্যান্য Iterable	না	হ্যাঁ"""