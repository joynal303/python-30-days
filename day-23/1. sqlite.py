#Lesson 1: Database কী?
"""এতদিন আমরা Python-এ Data সংরক্ষণের জন্য List, Dictionary, JSON এবং File ব্যবহার করেছি।

কিন্তু ধরো, আমাদের PetCare System-এ ১০,০০০ জন User আছে। প্রত্যেকের নাম, বয়স, ফোন নম্বর ও Email সংরক্ষণ করতে হবে।

তখন Database ব্যবহার করা সুবিধাজনক।

Database হলো এমন একটি ব্যবস্থা যেখানে তথ্য নিয়ম অনুযায়ী সংরক্ষণ, খোঁজা, পরিবর্তন এবং মুছে ফেলা যায়।
File বনাম Database
বিষয়	File (TXT/JSON)	Database
Data সংরক্ষণ	সম্ভব	সম্ভব
Search	তুলনামূলক কঠিন	সহজ ও দ্রুত
Update	নিজে পরিচালনা করতে হয়	SQL দিয়ে সহজ
বড় Data	পরিচালনা কঠিন হতে পারে	বেশি উপযোগী
Multiple Users	সীমাবদ্ধতা আছে	ভালোভাবে সমর্থন করে"""

#Lesson 2: SQLite কী?
"""একটি Lightweight Database Engine। 
আলাদা Database Server ছাড়াই কাজ করে।Python-এর 
মধ্যে sqlite3 নামে Built-in Module আছে। 
তাই আলাদা Library Install করতে হবে না।"""

#Lesson 3: Database তৈরি, প্রথমে একটি Python File তৈরি করো:
#day-23/database.py