from sqlalchemy.orm import Session

from app.models.task import Task


def get_database_context(
    db: Session,
) -> str:

    pending_tasks = (
        db.query(Task)
        .filter(Task.completed == False)
        .order_by(Task.task_date)
        .all()
    )
    print(pending_tasks)
    if not pending_tasks:
        return "No pending tasks."

    context = "Pending Tasks:\n\n"

    for task in pending_tasks:
        context += (
            f"- {task.title}"
            f" ({task.task_date})\n"
        )

    return context