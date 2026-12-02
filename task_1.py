# DECODELABS - PYTHON PROJECT 1
# TO-DO LIST APPLICATION

tasks = []

while True:
    print("\n===== MY TO-DO LIST =====")
    print("1. Add a Task")
    print("2. View All Tasks")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        task = input("Enter your task: ")

        tasks.append(task)

        print("Task added successfully!")

    elif choice == "2":
        print("\n===== YOUR TASKS =====")

        if len(tasks) == 0:
            print("No tasks available.")

        else:
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")

    elif choice == "3":
        print("Thank you for using the To-Do List!")
        break

    else:
        print("Invalid choice. Please try again.")