name = input("Enter Your Name: ")
mark = int(input("Enter Mark: "))

if mark < 0 or mark > 100:
    print("Invalid Marks!")
else:
    if mark >= 80:
        grade = "A+"
    elif mark >= 70:
        grade = "A"
    elif mark >= 60:
        grade = "A-"
    elif mark >= 50:
        grade = "B"
    elif mark >= 40:
        grade = "C"
    else:
        grade = "Fail"
    print("\n===== Student Result =====")
    print(f"Name: {name}")
    print(f"Marks: {mark}")
    print(f"Grade: {grade}")