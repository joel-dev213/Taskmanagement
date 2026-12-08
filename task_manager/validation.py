from datetime import datetime


def validate_task_title(title):
    """Validate that a task title is a non-empty string."""
    if not isinstance(title, str):
        raise ValueError("Task title is required and must be a non-empty string.")
    if len(title.strip()) == 0:
        raise ValueError("Task title is required and must be a non-empty string.")
    return True


def validate_task_description(description):
    """Validate that a task description is a non-empty string."""
    if not isinstance(description, str):
        raise ValueError("Task description is required and must be a non-empty string.")
    if len(description.strip()) == 0:
        raise ValueError("Task description is required and must be a non-empty string.")
    if len(description) > 500:
        raise ValueError("Task description must be 500 characters or fewer.")
    return True


def validate_due_date(due_date):
    """Validate that a due date is provided in YYYY-MM-DD format."""
    if not isinstance(due_date, str):
        raise ValueError("Due date is required and must be a non-empty string in YYYY-MM-DD format.")
    if len(due_date.strip()) == 0:
        raise ValueError("Due date is required and must be a non-empty string in YYYY-MM-DD format.")

    normalized_due_date = due_date.strip()
    try:
        parsed_date = datetime.strptime(normalized_due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError(
            "Invalid due date. Please enter a valid calendar date in YYYY-MM-DD format (e.g., 2026-12-08)."
        )

    if parsed_date.strftime("%Y-%m-%d") != normalized_due_date:
        raise ValueError(
            "Invalid due date. Please use zero-padded YYYY-MM-DD format (e.g., 2026-12-08)."
        )
    return True


def validate_task_index(index, tasks):
    """Validate that a task index refers to an existing task."""
    if isinstance(index, bool) or not isinstance(index, int):
        try:
            index = int(index)
        except (TypeError, ValueError):
            raise ValueError("Task index must be an integer.")

    if len(tasks) == 0:
        raise ValueError("No tasks available.")

    if index < 1 or index > len(tasks):
        raise IndexError(
            f"Task index out of range. Please enter a number between 1 and {len(tasks)}."
        )

    return index
