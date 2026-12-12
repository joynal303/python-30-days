#১. Recursion কী?
"""যখন কোনো Function নিজের 
ভেতর থেকে নিজেকেই Call করে, 
তখন তাকে Recursion বলে।

একটি Function কাজ করতে করতে আবার নিজেকেই Call করে।"""
def countdown(number):
    if number == 0:
        print("Done!")
    else:
        print(number)
        countdown(number - 1)

countdown(5)

#৩. Base Case কী?
#Recursion-এর সবচেয়ে গুরুত্বপূর্ণ বিষয় হলো Base Case।
"""if number == 0:
    print("Done!")
এটি হলো Base Case।
এর কাজ হলো Recursion কখন বন্ধ হবে তা নির্ধারণ করা।
Base Case না থাকলে কী হবে?
Function বারবার নিজেকে Call করতে থাকবে। 
একসময় Python RecursionError দিতে পারে।"""

#Factorial
"""Factorial হলো একটি সংখ্যার সঙ্গে তার চেয়ে ছোট সব ধনাত্মক পূর্ণসংখ্যার গুণফল।
যেমন:
\[
5! = 5 \times 4 \times 3 \times 2 \times 1 = 120
\]"""
def factorial(number):
    if number == 1:
        return 1
    return number * factorial(number - 1)

print(factorial(5))

#৫. Recursion কোথায় কাজে লাগে?
"""- Factorial Calculation
- Tree Data Structure
- File Folder Traversal
- Searching Algorithms
- কিছু Mathematical Problems
তবে সব সমস্যায় Recursion ব্যবহার করা ভালো নয়। অনেক ক্ষেত্রে Loop বেশি সহজ ও কার্যকর।"""

#PRACTICE
def countdown(number):
    print(number)
    if number == 1:
        print("Finished!")
    else:
        countdown(number - 1)

countdown(5)

#practice
def factorial(num):
    if num == 0:
        return 1
    else:
        return num * factorial(num - 1)

result = factorial(5)
print(result)

#Recursion বনাম Loop
"""Python-এ একই কাজ Recursion এবং Loop—দুইভাবেই করা যায়।
১. Factorial using Loop
আগে আমরা Recursion দিয়ে Factorial করেছি। এবার Loop দিয়ে করি।"""

def factorial_loop(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

print(factorial_loop(5))

"""বিষয়	Loop	Recursion
কাজ	বারবার Loop চলে	Function নিজেকে Call করে
Stop condition	Loop condition	Base Case
Memory	সাধারণত কম লাগে	Function Call Stack লাগে
ব্যবহার	সাধারণ পুনরাবৃত্ত কাজ	Tree ও Nested Structure-এর 
মতো সমস্যা
কোনটি ভালো
সাধারণ কাজের ক্ষেত্রে Loop অনেক সময় সহজ ও কার্যকর। 
তবে কিছু সমস্যা Recursion দিয়ে সহজে সমাধান করা যায়।"""

def sum_numbers(num):
    if num == 0:
        return 0
    else:
        return num + sum_numbers(num - 1)

print(sum_numbers(5))

"""Python-এ বর্তমানে যেসব ক্ষেত্রে Recursion ব্যবহার করা হয়, সেগুলোর একটি তালিকা দিচ্ছি।
Python-এ Recursion-এর ব্যবহার
ক্রম	ক্ষেত্র	ব্যবহার
1	Tree Traversal	Tree-এর সব Node খুঁজে বের করা
2	Binary Search	Sorted List-এ দ্রুত Search
3	Merge Sort	বড় List-কে ভাগ করে Sort করা
4	Quick Sort	List-কে Partition করে Sort করা
5	Graph Traversal (DFS)	Graph-এর Node অনুসন্ধান
6	Backtracking	Sudoku, Maze Solving
7	Factorial	কোনো সংখ্যার Factorial বের করা
8	Fibonacci	Fibonacci Series তৈরি
9	Tower of Hanoi	Disk সরানোর সমস্যা সমাধান
10	Nested List	Nested List-এর সব Element খুঁজে বের করা
11	File System	Folder ও Subfolder অনুসন্ধান
12	Directory Traversal	Computer-এর Directory ঘুরে দেখা
13	Permutations	বিভিন্ন সম্ভাব্য Arrangement তৈরি
14	Combinations	বিভিন্ন Combination তৈরি
15	Divide and Conquer	বড় Problem-কে ছোট Problem-এ ভাগ করা

বাস্তব জীবনে কোথায় কাজে লাগে?
- Web Development: Nested Data ও Tree Structure পরিচালনা।
- AI Engineering: Search, Backtracking এবং Tree-based Algorithm।
- Data Structures: Tree ও Graph নিয়ে কাজ।
- Game Development: Maze Solving এবং Game Search।
- Operating System: Directory ও File Structure অনুসন্ধান।
- Algorithm Engineering: Sorting ও Searching।
একটি গুরুত্বপূর্ণ বিষয়: এসব কাজের সবগুলোতেই Recursion বাধ্যতামূলক নয়। অনেক ক্ষেত্রেই Loop বা অন্য পদ্ধতিও ব্যবহার করা যায়।

তোমার Python শেখার Roadmap অনুযায়ী Recursion-এর ধারণা আপাতত শেষ। পরে Data Structures ও Algorithms শেখার সময় এগুলো বাস্তবে ব্যবহার করব।"""