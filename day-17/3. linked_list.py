#1. Linked List কী?
"""Linked List হলো এমন একটি Data Structure, 
যেখানে Data আলাদা আলাদা Node-এর মধ্যে সংরক্ষিত 
থাকে এবং প্রতিটি Node পরবর্তী Node-এর সঙ্গে Link করা থাকে।

একটি Node-এর সাধারণত দুটি অংশ থাকে:
1. Data — যে তথ্য সংরক্ষণ করা হয়।
2. Next — পরবর্তী Node-এর Reference।

উদাহরণ:

10 → 20 → 30 → None

এখানে:
- প্রথম Node-এ 10
- দ্বিতীয় Node-এ 20
- তৃতীয় Node-এ 30
- None বোঝায় এরপর আর কোনো Node নেই"""

#2. Node তৈরি করা
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3

print(node1.data)
print(node1.next.data)
print(node1.next.next.data)

#3. কীভাবে Link তৈরি হলো?
#node1.next = node2
#node2.next = node3
"""অর্থ node2-এর পরবর্তী Node হবে node3।

তাহলে Link দাঁড়াল:
node1 → node2 → node3 → None

4. List ও Linked List-এর পার্থক্য
Python List	Linked List
Element সরাসরি সংরক্ষণ করে	Node-এর মাধ্যমে সংরক্ষণ করে
Index দিয়ে Access করা যায়	Node ধরে ধরে যেতে হয়
Dynamic resizing internally পরিচালিত হয়	Node প্রয়োজন অনুযায়ী তৈরি হয়
list.append() সহজ	Node ও Link পরিচালনা করতে হয়"""

#পরবর্তী বিষয়: Linked List Traversal
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

node1.next = node2
node2.next = node3

current = node1

while current is not None:
    print(current.data)
    current = current.next

#কীভাবে কাজ করছে?
"""current = node1
current প্রথম Node-কে নির্দেশ করছে।
while current is not None:
যতক্ষণ Node আছে, Loop চলবে।
print(current.data)
বর্তমান Node-এর Data print করবে।
current = current.next
পরবর্তী Node-এ চলে যাবে।
এভাবে সব Node শেষ হলে current = None হবে এবং Loop বন্ধ হবে।"""

#Linked List Practice-এর সম্পূর্ণ Code দেখি।
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

node1 = Node(100)
node2 = Node(200)
node3 = Node(300)

node1.next = node2
node2.next = node3

current = node1

while current is not None:
    print(current.data)
    current = current.next

#এবার নতুন বিষয়: Linked List Insertion
"""Insertion মানে Linked List-এর মধ্যে নতুন Node যোগ করা।
আগে ছিল:
100 → 200 → 300 → None
এখন 200-এর পরে 250 যোগ করতে চাই।"""

"""new_node.next = node2.next
node2.next = new_node

ধাপে ধাপে:
1. new_node.next = node2.next → নতুন Node-এর পরবর্তী Node হবে 300।
2. node2.next = new_node → 200-এর পরবর্তী Node হবে 250।
ফলে:

100 → 200 → 250 → 300 → None

এটাই Linked List-এর Insertion-এর মূল ধারণা।

পরবর্তী ধাপে আমরা পুরো Linked List-এর মধ্যে 
নতুন Node যোগ করার জন্য একটি reusable insert_after() 
method তৈরি করব।"""

#Linked List-এর Insertion Method তৈরি করি।
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_after(self, target, data):
        current = self.head

        while current is not None:
            if current.data == target:
                new_node = Node(data)
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next

        print("Target Node Not Found")

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

linked_list = LinkedList()

linked_list.head = Node(100)
linked_list.head.next = Node(200)
linked_list.head.next.next = Node(300)

print("Before Insertion:")
linked_list.display()

linked_list.insert_after(200, 250)

print("After Insertion:")
linked_list.display()

"""Before Insertion:
100 -> 200 -> 300 -> None

After Insertion:
100 -> 200 -> 250 -> 300 -> None"""

#2. গুরুত্বপূর্ণ অংশ বুঝি
"""current = self.head
Linked List-এর প্রথম Node থেকে খোঁজা শুরু হয়।
if current.data == target:
বর্তমান Node-এর Data আমাদের target-এর সমান কি না পরীক্ষা করে।
new_node = Node(data)
new_node.next = current.next
current.next = new_node
এই দুটি লাইনই Insertion-এর মূল কাজ।"""

#Deletion in linklist
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_after(self, target, data):
        current = self.head

        while current is not None:
            if current.data == target:
                new_node = Node(data)
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next

        print("Target Node Not Found")

    def delete(self, target):
        current = self.head

        if current is not None and current.data == target:
            self.head = current.next
            return

        while current is not None and current.next is not None:
            if current.next.data == target:
                current.next = current.next.next
                return
            current = current.next

        print("Target Node Not Found")

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

linked_list = LinkedList()

linked_list.head = Node(10)
linked_list.head.next = Node(20)
linked_list.head.next.next = Node(30)
linked_list.head.next.next.next = Node(40)
linked_list.head.next.next.next.next = Node(50)

print("Original Linked List:")
linked_list.display()

linked_list.insert_after(20, 25)
print("\nAfter Insertion:")
linked_list.display()

linked_list.delete(10)
print("\nAfter Deleting 10:")
linked_list.display()

linked_list.delete(40)
print("\nAfter Deleting 40:")
linked_list.display()

#Linked List-এ insert_at_beginning()
#1. insert_at_beginning() Linked List-এর শুরুতে নতুন Node যোগ করবে।
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

linked_list = LinkedList()

linked_list.insert_at_beginning(30)
linked_list.insert_at_beginning(20)
linked_list.insert_at_beginning(10)

linked_list.display()
"""কীভাবে কাজ করে?
1. নতুন Node তৈরি হয়।
2. নতুন Node-এর next পুরোনো Head-কে নির্দেশ করে।
3. নতুন Node-কে Head বানানো হয়।"""


#insert_at_end(). insert_at_end(), Linked List-এর শেষে নতুন Node যোগ করবে।

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

linked_list = LinkedList()

linked_list.insert_at_end(10)
linked_list.insert_at_end(20)
linked_list.insert_at_end(30)

linked_list.display()

"""3. চারটি Insertion Method-এর পার্থক্য
Method	কাজ
insert_at_beginning()	শুরুতে যোগ
insert_at_end()	শেষে যোগ
insert_after()	নির্দিষ্ট Node-এর পরে যোগ
delete()	নির্দিষ্ট Node মুছে ফেলা"""