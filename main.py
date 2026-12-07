
from task_manager.storage import load_tasks, save_tasks
from task_manager.operations import (
    add_task,
    view_tasks,
    complete_task,
    delete_task
)

tasks = load_tasks()


def show_menu():
    print("\n=========== TASK MANAGER ===========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    print("====================================")
    return input("Enter your choice: ")


while True:
    choice = show_menu()

    if choice == "1":
        title = input("Enter task name: ")

        if add_task(tasks, title):
            save_tasks(tasks)
            print("Task added successfully!")
        else:
            print("Task name cannot be empty.")

    elif choice == "2":
        if tasks:
            view_tasks(tasks)
        else:
            print("No tasks available.")

    elif choice == "3":
        if not tasks:
            print("No tasks available.")
            continue

        view_tasks(tasks)

        try:
            number = int(input("Enter task number to complete: "))

            if complete_task(tasks, number):
                save_tasks(tasks)
                print("Task completed successfully!")
            else:
                print("Invalid task number or task already completed.")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":
        if not tasks:
            print("No tasks available.")
            continue

        view_tasks(tasks)

        try:
            number = int(input("Enter task number to delete: "))

            if delete_task(tasks, number):
                save_tasks(tasks)
                print("Task deleted successfully!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")

