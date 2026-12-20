import json
import os

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)

def show(tasks):
    if not tasks:
        print("Inka tasks levu.")
        return

    print("\n--- Tasks ---")
    for i, t in enumerate(tasks, 1):
        status = "✔" if t["done"] else " "
        print(f"{i}. [{status}] {t['title']}")

tasks = load_tasks()

while True:
    print("\n1. Show  2. Add  3. Done  4. Delete  5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        show(tasks)

    elif choice == "2":
        title = input("Task: ").strip()
        if title:
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)
            print("Task added!")
            show(tasks)
        else:
            print("Task empty undakudadhu.")

    elif choice == "3":
        show(tasks)
        try:
            n = int(input("Task number: "))
            tasks[n - 1]["done"] = True
            save_tasks(tasks)
            print("Task completed!")
        except (ValueError, IndexError):
            print("Valid task number ivvandi.")

    elif choice == "4":
        show(tasks)
        try:
            n = int(input("Task number: "))
            removed = tasks.pop(n - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['title']}")
        except (ValueError, IndexError):
            print("Valid task number ivvandi.")

    elif choice == "5":
        print("Bye!")
        break

    else:
        print("Invalid choice.")