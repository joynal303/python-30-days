#Day 22: Regular Expressions (Regex)
"""আজ শিখব Python দিয়ে Text-এর মধ্যে নির্দিষ্ট Pattern খুঁজে বের করা, 
Match করা এবং Validate করা।"""

#১. Regex কী?
"""Regex হলো এমন একটি পদ্ধতি, যার মাধ্যমে Text-এর মধ্যে নির্দিষ্ট Pattern খুঁজে পাওয়া যায়।

উদাহরণ:
- Email Address খুঁজে বের করা।
- Phone Number Validate করা।
- Password-এর শর্ত পরীক্ষা করা।
- Text থেকে Number বের করা।
- অপ্রয়োজনীয় Character সরানো।"""

#২. Python-এ Regex ব্যবহার
#Python-এ Regex-এর জন্য re Module ব্যবহার করা হয়।
import re
text = "My phone number is 01712345678"
result = re.search(r"\d+", text)
print(result.group())

#practice
import re
text = "Abedin is 28 years old"
result = re.search(r"\d+", text)
print(result.group())

#Day 22: Regex Special Characters
"""Symbol	অর্থ	উদাহরণ
    \d	Digit (0–9)	123
    \w	Letter, Digit, Underscore	Abedin_28
    \s	Whitespace	Space
    .	যেকোনো একটি Character	a, 1, @
    +	এক বা একাধিক	\d+
    *	শূন্য বা একাধিক	\d*
    ?	শূন্য বা একটি	\d?
    ^	Text-এর শুরু	^Hello
    $	Text-এর শেষ	end$  """

#পরবর্তী বিষয়: Character Sets []
"""Regex-এ [] ব্যবহার করে নির্দিষ্ট Character বা Range খুঁজতে পারি।"""
import re
text = "Abedin 123 Rahim 456"
result = re.findall(r"[0-9]+", text)
print(result)

"""এখানে:
- [0-9] → 0 থেকে 9 পর্যন্ত যেকোনো Digit।
- [a-z] → ছোট হাতের English Letter।
- [A-Z] → বড় হাতের English Letter।
- [a-zA-Z] → ছোট ও বড় উভয় Letter।
- [0-9]+ → এক বা একাধিক Digit।"""

#practice
import re 
text = "Abedin Rahim Jamal"
result = re.findall(r"[A-Z][a-z]+", text)
print(result)

#Day 22 — পরবর্তী বিষয়: Negative Character Set
#[^...] দিয়ে নির্দিষ্ট কিছু অক্ষর বাদ দিয়ে বাকি অক্ষর খুঁজে পাওয়া যায়।
import re

text = "Abedin123Rahim456"
result = re.findall(r"[^0-9]+", text)
print(result)

#Practice
import re

text = "ABC123xyz456DEF"
result = re.findall(r"[^A-Z]+", text)
print(result)

"""পরবর্তী বিষয়: Quantifiers {}
Regex-এ {} দিয়ে নির্দিষ্ট সংখ্যক অক্ষর বা digit match করা যায়।
Pattern	অর্থ
\d{2}	ঠিক ২টি digit
\d{4}	ঠিক ৪টি digit
\d{2,4}	২ থেকে ৪টি digit
\d{2,}	কমপক্ষে ২টি digit"""

import re

text = "12 123 1234 12345"
result = re.findall(r"\d{2,4}", text)
print(result)

"""এবার একটি গুরুত্বপূর্ণ বিষয়: re.match() বনাম re.search()
- re.match() → শুধু text-এর শুরু থেকে match খোঁজে।
- re.search() → পুরো text-এর যেকোনো জায়গায় প্রথম match খোঁজে।"""

import re

text = "My age is 28"

print(re.match(r"\d+", text))
print(re.search(r"\d+", text).group())

"""None
28"""

text = "Abedin is 28 years old"
result = re.match(r"\w+", text)
print(result.group())

#এবার re.fullmatch()
#এটি পুরো text-কে pattern-এর সঙ্গে match হতে হবে।
import re

text = "Abedin123"

result = re.fullmatch(r"\w+", text)

if result:
    print("Valid")
else:
    print("Invalid")

    #Valid

#practice
import re

text = "Abedin 123"
result = re.fullmatch(r"\w+", text)
print(result)