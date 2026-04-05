import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from moringa_task_management_assignment.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks
)
def main():
    while True:
        print("--------------------------------")
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")
        print("--------------------------------")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")

            try:
                add_task(title, description, due_date)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            for i, task in enumerate(tasks):
                print(f"{i}. {task['title']} (Completed: {task['completed']})")

            try:
                index = int(input("Enter task index: "))
                mark_task_as_complete(index)
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif choice == "3":
            view_pending_tasks()

        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress:.2f}%")

        elif choice == "5":
            print("Exiting the program...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()