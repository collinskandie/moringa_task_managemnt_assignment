from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from moringa_task_management_assignment.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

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

def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        print("Invalid task index")
        return
    
    tasks[index]["completed"] = True
    print("Task marked as complete!")

def view_pending_tasks(tasks=tasks):
    pending = [t for t in tasks if not t["completed"]]

    if not pending:
        print("No pending tasks!")
        return

    for i, task in enumerate(pending):
        print(f"{i}. {task['title']} - Due: {task['due_date'].date()}")

def calculate_progress(tasks=tasks):
    if not tasks:
        return 0

    completed = sum(1 for t in tasks if t["completed"])
    progress = (completed / len(tasks)) * 100
    return progress