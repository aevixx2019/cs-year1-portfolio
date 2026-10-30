"""A command-line to-do list that saves tasks to a JSON file."""

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("todo_data.json")


def load_tasks() -> list[dict]:
    """Load tasks from the data file, or return an empty list."""
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text())
        except json.JSONDecodeError:
            return []
    return []


def save_tasks(tasks: list[dict]) -> None:
    """Save tasks to the data file."""
    DATA_FILE.write_text(json.dumps(tasks, indent=2))


def show_tasks(tasks: list[dict]) -> None:
    """Print all tasks with their numbers and done status."""
    if not tasks:
        print("No tasks yet.")
        return
    for number, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{number}. [{mark}] {task['title']}")


def ask_task_index(tasks: list[dict]) -> int | None:
    """Ask for a task number and return its list index, or None if invalid."""
    try:
        number = int(input("Task number: "))
    except ValueError:
        print("Please enter a whole number.")
        return None
    if 1 <= number <= len(tasks):
        return number - 1
    print("That task number does not exist.")
    return None


def main() -> None:
    """Run the to-do list menu."""
    tasks = load_tasks()
    while True:
        print("\n1) Show tasks  2) Add task  3) Complete task  4) Delete task  5) Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("Task title: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
                print("Task added.")
            else:
                print("Title cannot be empty.")
        elif choice == "3":
            show_tasks(tasks)
            index = ask_task_index(tasks)
            if index is not None:
                tasks[index]["done"] = True
                save_tasks(tasks)
                print("Task marked as done.")
        elif choice == "4":
            show_tasks(tasks)
            index = ask_task_index(tasks)
            if index is not None:
                removed = tasks.pop(index)
                save_tasks(tasks)
                print(f"Deleted: {removed['title']}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
