"""Requirements:
একটি Password Input নিতে হবে। তারপর পরীক্ষা করতে হবে:
1. Password কমপক্ষে 8 characters কি না।
2. অন্তত একটি Uppercase letter আছে কি না।
3. অন্তত একটি Lowercase letter আছে কি না।
4. অন্তত একটি Number আছে কি না।
5. অন্তত একটি Special Character আছে কি না।
সব শর্ত পূরণ হলে Strong Password দেখাবে।
অন্যথায় Weak Password দেখাবে।"""


password = input("Enter Password: ")

has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_special = any(not char.isalnum() for char in password)
has_length = len(password) >= 8

if has_length and has_upper and has_lower and has_digit and has_special:
    print("Strong Password")
else:
    print("Weak Password")
    print("Password must contain:")
    print("- At least 8 characters")
    print("- At least one uppercase letter")
    print("- At least one lowercase letter")
    print("- At least one number")
    print("- At least one special character")
