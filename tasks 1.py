tasks = []

def show_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            status = "✔" if task["done"] else "✘"
            print(f"{i}. {task['title']} [{status}]")

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter task: ")
        tasks.append({"title": title, "done": False})

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()
        index = int(input("Task number: ")) - 1
        tasks[index]["done"] = True

    elif choice == "4":
        show_tasks()
        index = int(input("Task number: ")) - 1
        tasks.pop(index)

    elif choice == "5":
        break
    else:
        print("Invalid choice")