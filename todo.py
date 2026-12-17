
# Python To-Do List Application
# A simple beginner-friendly project

tasks = []

while True:

    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    try:
        Application = int(input("\nEnter your choice: "))

    except ValueError:
        print("Please enter a valid number!")
        continue

    if Application == 1:

        print("\n--- Add Task ---")
        a = input("Enter a Task: ")

        if a.strip() == "":
            print("Task cannot be empty!")
        else:
            tasks.append(a)
            print("Task Added Successfully!")

    elif Application == 2:

        print("\n--- View Tasks ---")

        if len(tasks) == 0:
            print("No Tasks Available")

        else:
            for i, task in enumerate(tasks, 1):
                print(i, task)

    elif Application == 3:

        print("\n--- Delete Task ---")

        if len(tasks) == 0:
            print("No Tasks Available")

        else:
            for i, task in enumerate(tasks, 1):
                print(i, task)

            try:
                b = int(input("Enter Task Number to Delete: "))

                if b >= 1 and b <= len(tasks):
                    tasks.pop(b - 1)
                    print("Task Deleted Successfully!")

                else:
                    print("Invalid Task Number")

            except ValueError:
                print("Please enter a valid task number!")

    elif Application == 4:

        print("\nThank you for using To-Do List Application!")
        print("Goodbye!")
        break

    else:
        print("Invalid Choice! Please select between 1 and 4.")
