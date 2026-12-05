
import json
import os

FILE = "tasks.json"


def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_tasks(tasks):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)


def add_task(tasks):
    name = input("Task name: ").strip()
    if name:
        tasks.append({"name": name, "done": False})
        save_tasks(tasks)
        print("Task added successfully!")


def list_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    for i, task in enumerate(tasks, 1):
        status = "DONE" if task["done"] else "PENDING"
        print(f"{i}. {task['name']} [{status}]")


def complete_task(tasks):
    list_tasks(tasks)
    try:
        number = int(input("Task number: "))
        tasks[number - 1]["done"] = True
        save_tasks(tasks)
        print("Task completed!")
    except (ValueError, IndexError):
        print("Invalid task number!")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TASKFLOW =====")
        print("1. Add task")
        print("2. List tasks")
        print("3. Complete task")
        print("0. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "0":
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()

