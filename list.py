#To-Do List Application

tasks = []

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added successfully.")

    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(i + 1, ".", tasks[i])

    elif choice == 3:
        task_no = int(input("Enter task number to mark as completed: "))
        print("Task completed:", tasks[task_no - 1])
        tasks[task_no - 1] = tasks[task_no - 1] + " (Completed)"

    elif choice == 4:
        task_no = int(input("Enter task number to delete: "))
        print("Task deleted:", tasks[task_no - 1])
        tasks.pop(task_no - 1)

    elif choice == 5:
        print("Exiting To-Do List Application.")
        break

    else:
        print("Invalid choice. Try again.")
