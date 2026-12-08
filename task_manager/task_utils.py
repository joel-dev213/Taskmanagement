import sys

from .validation import (
    validate_due_date,
    validate_task_description,
    validate_task_index,
    validate_task_title,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    """Add a new task after validating its fields."""
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return task


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    """Mark a task as complete by its index."""
    index = validate_task_index(index, tasks)
    task_index = index - 1

    if tasks[task_index]["completed"]:
        print("Task is already marked as complete.")
        return tasks[task_index]

    tasks[task_index]["completed"] = True
    print("Task marked as complete!")
    return tasks[task_index]


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    """Display and return all tasks that are not yet completed."""
    pending_tasks = [
        (index, task) for index, task in enumerate(tasks) if not task.get("completed", False)
    ]

    if len(pending_tasks) == 0:
        print("No pending tasks.")
        return []

    print("Pending Tasks:")
    for index, task in pending_tasks:
        display_index = index + 1
        print(
            f"{display_index}. {task.get('title', 'Untitled')} - "
            f"{task.get('description', '')} (Due: {task.get('due_date', 'N/A')})"
        )
    return pending_tasks


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """Calculate and display the percentage of completed tasks."""
    total_tasks = len(tasks)
    if total_tasks == 0:
        progress = 0.0
    else:
        completed_tasks = sum(1 for task in tasks if task.get("completed", False))
        progress = (completed_tasks / total_tasks) * 100

    if not sys.flags.interactive:
        print(progress)
    return progress
