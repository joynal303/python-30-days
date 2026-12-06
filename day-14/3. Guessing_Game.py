"""Requirements
1. random Module ব্যবহার করে 1 থেকে 100-এর মধ্যে একটি Number তৈরি করবে।
2. User Number Guess করবে।
3. Guess করা Number বেশি হলে Too High! দেখাবে।
4. কম হলে Too Low! দেখাবে।
5. সঠিক হলে Congratulations! You Won! দেখাবে।
6. মোট কতবার Guess করেছে তা দেখাবে।"""


import random

secret_number = random.randint(1, 100)
attempts = 0

print("===== Number Guessing Game =====")
print("Guess a number between 1 and 100.")

while True:
    guess = int(input("Enter Your Guess: "))
    attempts += 1

    if guess < 1 or guess > 100:
        print("Please enter a number between 1 and 100!")
    elif guess > secret_number:
        print("Too High! Try Again.")
    elif guess < secret_number:
        print("Too Low! Try Again.")
    else:
        print("Congratulations! You Won!")
        print(f"Secret Number: {secret_number}")
        print(f"Total Attempts: {attempts}")
        break
