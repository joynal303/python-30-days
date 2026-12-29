#re.sub() — Text Replace করা
"""re.sub() ব্যবহার করে কোনো text-এর নির্দিষ্ট অংশ খুঁজে অন্য text দিয়ে Replace করা যায়।"""
import re

text = "My phone number is 01712345678"
result = re.sub(r"\d", "*", text)
print(result)

"""কীভাবে কাজ করল?
- re.sub() → Replace করে।
- r"\d" → সব digit খুঁজে।
- "*" → প্রতিটি digit-এর জায়গায় * বসায়।
- text → যে text-এর মধ্যে কাজ করবে।"""

import re

text = "Abedin123Rahim456"
result = re.sub(r"\d+", "", text)
print(result)

#এবার re.split() — Text ভাগ করা
#re.split() নির্দিষ্ট pattern অনুযায়ী text-কে ভাগ করে List তৈরি করে।

import re

text = "Abedin, Rahim; Jamal"
result = re.split(r"[,;]\s*", text)
print(result)

"""- [,;] → comma অথবা semicolon।
- \s* → separator-এর পরে থাকা zero বা একাধিক whitespace।"""

import re

text = "Python-AI,Data Science ML"
result = re.split(r"[-,\s]+", text)
print(result)

"""r"[-,\s]+" এর অর্থ:
- - → Hyphen
- , → Comma
- \s → Space বা whitespace
- + → এক বা একাধিক separator"""

#গুরুত্বপূর্ণ বিষয়: re.compile()
"""একই Regex Pattern বারবার ব্যবহার করতে হলে 
re.compile() দিয়ে Pattern তৈরি করে রাখা যায়।"""

import re

pattern = re.compile(r"\d+")

text1 = "Abedin is 28"
text2 = "Rahim is 25"

print(pattern.findall(text1))
print(pattern.findall(text2))

#Practice
import re

pattern = re.compile(r"[A-Z][a-z]+")

text = "Abedin Rahim Jamal"
result = pattern.findall(text)
print(result)

"""বাস্তবে Regex কোথায় কাজে লাগবে?
- Email validation
- Phone number validation
- Password checking
- Text cleaning
- Website থেকে প্রয়োজনীয় তথ্য Extract করা
- Data preprocessing"""

