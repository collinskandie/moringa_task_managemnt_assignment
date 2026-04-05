from datetime import datetime

# =========================
# VALIDATION FUNCTIONS
# =========================
def validate_task_title(title):
    if not title:
        raise ValueError("Title cannot be empty")
    
    if len(title.strip()) == 0:
        raise ValueError("Title cannot be empty")
    
    return title.strip()


def validate_task_description(description):
    if not description:
        raise ValueError("Description cannot be empty")
    
    if len(description.strip()) == 0:
        raise ValueError("Description cannot be empty")
    
    return description.strip()

def validate_due_date(due_date):
    try:
        return datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format")


# =========================
# TASK MANAGEMENT LOGIC
# =========================
tasks = []

def add_task(title, description, due_date):
    title = validate_task_title(title)
    description = validate_task_description(description)
    due_date = validate_due_date(due_date)

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")


def mark_task_as_complete(index):
    if index < 0 or index >= len(tasks):
        print("Invalid task index")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks():
    pending = [t for t in tasks if not t["completed"]]

    if len(pending) == 0:
        print("No pending tasks!")
        return

    for i, task in enumerate(pending):
        print(f"{i}. {task['title']} - Due: {task['due_date'].date()}")


def calculate_progress(tasks_list=None):
    if tasks_list is None:
        tasks_list = tasks

    if len(tasks_list) == 0:
        return 0

    completed = sum(1 for t in tasks_list if t["completed"])
    return (completed / len(tasks_list)) * 100


# =========================
# MAIN PROGRAM
# =========================
def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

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
                # index = int(input("Enter task index: "))
                index = int(input("Enter task index: ")) - 1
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