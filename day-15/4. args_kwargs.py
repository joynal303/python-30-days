#Lesson 5: *args এবং **kwargs একসঙ্গে
"""আজ শিখব একটি Function-এর মধ্যে কীভাবে *args এবং 
**kwargs একসঙ্গে ব্যবহার করতে হয়।
এটি বাস্তব Project তৈরির সময় অনেক কাজে লাগবে।"""

#১. দুটো একসঙ্গে কেন প্রয়োজন?
"""ধরো, তোমার PetCare System-এ একটি Pet-এর নাম, 
একাধিক চিকিৎসার খরচ এবং অন্যান্য তথ্য সংরক্ষণ করতে হবে।
এখানে:
- pet_name → Pet-এর নাম।
- *costs → একাধিক চিকিৎসার খরচ।
- **details → বয়স, রং, খাবার, মালিকের নাম ইত্যাদি।"""

def pet_profile(pet_name, *costs, **details):
    print(pet_name)
    print(costs)
    print(details)

pet_profile("Tommy", 500, 300, 700, age=3, color="Brown", owner="Abedin")