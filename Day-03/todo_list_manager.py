tasks = []

while True:
    print("\nPERSONAL TO-DO MANAGER")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":
        number = input("Enter task number: ")

        if number.isdigit():
            index = int(number) - 1

            if 0 <= index < len(tasks):
                tasks.pop(index)
                print("Task removed successfully!")
            else:
                print("Invalid task number!")
        else:
            print("Please enter a valid number.")

    elif choice == "4":
        print("Thank you for using To-Do Manager!")
        break

    else:
        print("Invalid choice. Try again.")
