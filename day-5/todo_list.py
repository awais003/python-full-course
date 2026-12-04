# Todo List App

tasks = []

while True:
    print("\n=======TODO LIST APP=========")
    print("1. Add Task")
    print("2. View Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)

        print("Task added successfully")
    elif choice == "2":
        if len(tasks) == 0:
            print("Your task is empty")
        else:
            print("\nYour tasks:")

            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":
        if len(tasks) == 0:
            print("Task list is empty")
        else:
            print("\n Your tasks:")

            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            task_number = int(input("Enter task number to remove"))

            if task_number >= 1 and task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                print(f"Removed: {removed_task}")
            else:
                print("Invalid task number")

    elif choice == "4":
        print("Tak you for using To-Do List App")
        break
    else:
        print("Invalid option! please try again")


