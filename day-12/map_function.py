"""Day 12 — Lesson 3: map() Function
এবার শিখব Python-এর map() function।
কেন প্রয়োজন?
ধরো, তোমার কাছে ৫টি সংখ্যা আছে।
 তুমি প্রতিটি সংখ্যার বর্গ (Square) বের করতে চাও।"""

 #সাধারণ পদ্ধতি:
numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num * num)
print(squares)

#এবার একই কাজ map() দিয়ে করি।
numbers = [1, 2, 3, 4, 5]
def square(num):
    return num * num
result = map(square, numbers)
print(list(result))
#map(function, iterable)

"""function → প্রতিটি উপাদানের ওপর যে কাজ করবে।
iterable → যে List বা Collection-এর ওপর কাজ করবে।
list(result) → ফলাফলকে List-এ রূপান্তর করে।"""

#Lambda-এর সঙ্গে map()
numbers = [1, 2, 3, 4, 5]
result = map(lambda num: num * num, numbers)
print(list(result))

#এবার তোমার অনুশীলন
#তোমাকে এই List দেওয়া হলো:
numbers = [2, 4, 6, 8, 10]
result = map(lambda num: num * 2, numbers)
print(list(result))

#একটি List থেকে শুধু জোড় সংখ্যা বের করা।
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = filter(lambda num: num % 2 == 0, numbers)
print(list(result))

#এই List থেকে শুধু বিজোড় সংখ্যা বের করো:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = filter(lambda num: num%2 !=0, numbers)
print(list(result))

numbers = [2, 4, 6, 8, 10, 12]
result = filter(lambda num: num>5, numbers)
print(list(result))