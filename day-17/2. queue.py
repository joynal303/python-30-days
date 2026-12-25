#নতুন বিষয়: Queue

"""Stack-এ সর্বশেষ Data আগে বের হয় (LIFO)।
কিন্তু Queue-তে প্রথমে প্রবেশ করা Data-ই প্রথমে বের হয় (FIFO)।
বাস্তব উদাহরণ: ব্যাংকের লাইনে প্রথমে যে ব্যক্তি দাঁড়ায়, 
সাধারণত সে-ই প্রথমে সেবা পায়।"""

"""1. Queue কী?
Queue হলো এমন একটি Data Structure, 
যেখানে প্রথমে যে Data প্রবেশ করে, সেটিই প্রথমে বের হয়।
একে বলে FIFO (First In, First Out)।
উদাহরণ: ব্যাংকের লাইনে প্রথমে আসা ব্যক্তি প্রথমে সেবা পান।

2. Python দিয়ে Queue তৈরি
Queue-এর জন্য Python-এর collections 
module থেকে deque ব্যবহার করা ভালো।"""

from collections import deque

queue = deque()

queue.append("Abedin")
queue.append("Rahim")
queue.append("Jamal")

print(queue)

removed_person = queue.popleft()

print("Removed:", removed_person)
print("Remaining:", queue)

"""
১. collections কী?
collections হলো Python-এর একটি Built-in Module। 
এখানে বিভিন্ন ধরনের Data Structure নিয়ে কাজ করার জন্য বিশেষ tools আছে।

যেমন:
- Counter
- deque
- defaultdict
- namedtuple
২. deque কী?
deque-এর পূর্ণরূপ Double-Ended Queue।

এটি এমন একটি Data Structure, যেখানে দুই দিক 
থেকেই Data যোগ এবং বের করা যায়।
queue.popleft()
এটি deque-এর শুরু থেকে কার্যকরভাবে Data সরিয়ে দেয়।

৩. deque কেন ব্যবহার করি?
সাধারণ Python List দিয়ে Queue তৈরি করা যায়:
কিন্তু বড় List-এর শুরু থেকে pop(0) করলে পরবর্তী element-গুলোকে সরাতে হয়। 
এতে সময় বেশি লাগতে পারে।

3. দুটি গুরুত্বপূর্ণ Method
Method	কাজ
append()	Queue-এর শেষে Data যোগ করে
popleft()	Queue-এর শুরু থেকে Data বের করে
Stack বনাম Queue
Stack	Queue
LIFO	FIFO
append()	append()
pop()	popleft()
4. Queue কোথায় ব্যবহার হয়?
- Printer Job Management
- Customer Service System
- Task Scheduling
- Network Data Processing
- Breadth First Search (BFS)"""

#এবার একটি গুরুত্বপূর্ণ বিষয় শিখি: deque-এর দুই দিকেই Data যোগ ও বের করা যায়।
from collections import deque

queue = deque()

queue.append("Abedin")
queue.append("Rahim")
queue.appendleft("Jamal")

print(queue)

"""এখানে:
- append() → ডান পাশে Data যোগ করে।
- appendleft() → বাম পাশে Data যোগ করে।
- pop() → ডান পাশ থেকে Data বের করে।
- popleft() → বাম পাশ থেকে Data বের করে।"""

from collections import deque

queue = deque(["A", "B", "C"])

queue.appendleft("X")
queue.append("D")
queue.popleft()

print(queue)