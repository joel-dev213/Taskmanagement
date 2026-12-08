# Import functions from task_manager.task_utils package
from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)


# Define the main function
def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                add_task(title, description, due_date)
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            if not tasks:
                print("No tasks available to mark as complete.")
                continue

            print("Tasks:")
            for index, task in enumerate(tasks):
                status = "Completed" if task.get("completed") else "Pending"
                display_index = index + 1
                print(f"{display_index}. {task.get('title', 'Untitled')} [{status}]")

            index = input("Enter the index of the task to mark as complete: ").strip()
            try:
                mark_task_as_complete(index)
            except (ValueError, IndexError) as e:
                print(f"Error: {e}")

        elif choice == "3":
            view_pending_tasks()

        elif choice == "4":
            total = len(tasks)
            completed = sum(1 for task in tasks if task.get("completed"))
            progress = (completed / total * 100) if total > 0 else 0.0
            print(f"Progress: {progress}% ({completed}/{total} tasks completed)")

        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
