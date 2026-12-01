"""import csv

FILE_NAME = "day-11/students.csv"
choise = input("1 for add student, 2 for show student list, 3 for search student, 4 for delet student ")
if choise == "1":
    def add_student():
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        goal = input("Enter student goal: ")

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, age, goal])

        print("Student added successfully!")

    add_student()
elif choise == "2":
    def view_students():
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                print(
                    f"Name: {row['Name']}, "
                    f"Age: {row['Age']}, "
                    f"Goal: {row['Goal']}"
                )

    view_students()

elif choise == "3":
    def search_student():
        name = input("Enter student name: ")
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if name == row["Name"]:
                    print(
                    f"Name: {row['Name']}, "
                    f"Age: {row['Age']}, "
                    f"Goal: {row['Goal']}"
                )
                found = True
            if found == False:
                print("Student not found!")

elif choise == "4":
    
    def delete_student():
        name = input("Enter student name to delete: ")
        students = []
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if name == row["Name"]:
                    found = True
                else:
                    students.append(row)

        if found:
            with open(FILE_NAME, "w", newline="") as file:
                fieldnames = ["Name", "Age", "Goal"]

                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(students)

            print("Student deleted successfully!")
        else:
            print("Student not found!")
else:
    print("Chose Right Option")"""



import csv

FILE_NAME = "day-11/students.csv"

choice = input(
    "1 for add student \n"
    "2 for show student list \n"
    "3 for search student \n"
    "4 for delete student \n"
    "5 for update student \n"
)

if choice == "1":

    def add_student():
        name = input("Enter student name: ")
        age = input("Enter student age: ")
        goal = input("Enter student goal: ")

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, age, goal])

        print("Student added successfully!")

    add_student()

elif choice == "2":

    def view_students():
        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                print(
                    f"Name: {row['Name']}, "
                    f"Age: {row['Age']}, "
                    f"Goal: {row['Goal']}"
                )

    view_students()

elif choice == "3":

    def search_student():
        name = input("Enter student name: ")
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if name == row["Name"]:
                    print(
                        f"Name: {row['Name']}, "
                        f"Age: {row['Age']}, "
                        f"Goal: {row['Goal']}"
                    )
                    found = True

            if found == False:
                print("Student not found!")

    search_student()

elif choice == "4":

    def delete_student():
        name = input("Enter student name to delete: ")
        students = []
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if name == row["Name"]:
                    found = True
                else:
                    students.append(row)

        if found:
            with open(FILE_NAME, "w", newline="") as file:
                fieldnames = ["Name", "Age", "Goal"]

                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                writer.writeheader()
                writer.writerows(students)

            print("Student deleted successfully!")

        else:
            print("Student not found!")

    delete_student()

elif choice == "5":
    def update_student():
        name = input("Enter student name to update: ")

        students = []
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if name == row["Name"]:
                    new_age = input("Enter new age: ")
                    new_goal = input("Enter new goal: ")

                    row["Age"] = new_age
                    row["Goal"] = new_goal

                    found = True

                students.append(row)

        if found:
            with open(FILE_NAME, "w", newline="") as file:
                fieldnames = ["Name", "Age", "Goal"]

                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                writer.writeheader()
                writer.writerows(students)

            print("Student updated successfully!")

        else:
            print("Student not found!")
    update_student()

else:
    print("Choose the right option!")