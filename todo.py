tasks = []

while True:
    print("\nTo-Do List")
    print("1. Show tasks")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Quit")

    choice = input("Choose 1–4: ")

    if choice == "1":
        if tasks:
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")
        else:
            print("No tasks yet.")

    elif choice == "2":
        task = input("Enter a task: ").strip()
        if task:
            tasks.append(task)
            print("Task added.")

    elif choice == "3":
        if not tasks:
            print("There are no tasks to remove.")
            continue

        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task}")

        try:
            number = int(input("Task number to remove: "))
            removed = tasks.pop(number - 1)
            print(f"Removed: {removed}")
        except (ValueError, IndexError):
            print("Please enter a valid task number.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Choose 1, 2, 3, or 4.")