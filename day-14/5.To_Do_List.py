
tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        task = input("Enter New Task: ")
        tasks.append(task)
        print("Task Added Successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("Your Task List is Empty!")
        else:
            print("\n===== Your Tasks =====")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == "3":
        if len(tasks) == 0:
            print("No Tasks Available to Delete!")
        else:
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

            task_number = int(input("Enter Task Number to Delete: "))

            if 1 <= task_number <= len(tasks):
                deleted_task = tasks.pop(task_number - 1)
                print(f"'{deleted_task}' Deleted Successfully!")
            else:
                print("Invalid Task Number!")

    elif choice == "4":
        print("Thank You for Using To-Do List!")
        break

    else:
        print("Invalid Choice!")
