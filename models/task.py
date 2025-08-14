from datetime import datetime
from core.decorators import require_permission

class Task:
    def __init__(self, owner, title, due_date, task):
        from models.user import User
        from core.storage import generate_task_id

        self.owner = User.to_dict(owner) if hasattr(owner, "to_dict") else owner
        self.title = title
        self.due_date = datetime.fromisoformat(due_date) if isinstance(due_date, str) else due_date
        self.task = task
        self.status = 'pending'
        self.created_at = datetime.now()
        self.id = generate_task_id()

    def to_dict(self):
        return {
            "owner": self.owner,
            "title": self.title,
            "task_id": self.id,
            "task": self.task,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "due_date": self.due_date.isoformat(),
            "updated_at": self.updated_at.isoformat() if hasattr(self, "updated_at") else None
        }

    @classmethod
    def from_dict(cls, data):
        task = cls.__new__(cls)
        task.owner = data["owner"]
        task.title = data["title"]
        task.task = data["task"]
        task.status = data["status"]
        task.id = data.get("task_id") or data.get("id")
        task.created_at = datetime.fromisoformat(data["created_at"])
        task.due_date = datetime.fromisoformat(data["due_date"])
        return task


class ViewTask:
    def __init__(self, task: Task):
        self.task = task

    @require_permission("view_own_task")
    def view_own_task(self):
        return {
            "id": self.task.id,
            "title": self.task.title,
            "due_date": self.task.due_date.isoformat(),
            "task": self.task.task,
            "status": self.task.status,
            "created_at": self.task.created_at.isoformat(),
        }

    @require_permission("view_admin")
    def view_admin(self):
        return {
            "id": self.task.id,
            "title": self.task.title,
            "due_date": self.task.due_date.isoformat(),
            "task": self.task.task,
            "status": self.task.status,
            "created_at": self.task.created_at.isoformat(),
            "owner": self.task.owner
        }


class EditTask:
    def __init__(self, task: Task):
        self.task = task

    @require_permission("mark_as_complete")
    def mark_as_completed(self):
        self.task.status = 'completed'

    @require_permission("reschedule_own_task")
    def reschedule_own_task(self, new_due_date):
        self.task.due_date = datetime.fromisoformat(new_due_date) if isinstance(new_due_date, str) else new_due_date

    @require_permission("update_own_task")
    def update_own_task(self, new_title, new_due_date, new_task):
        self.task.title = new_title
        self.task.due_date = datetime.fromisoformat(new_due_date) if isinstance(new_due_date, str) else new_due_date
        self.task.task = new_task
        self.task.updated_at = datetime.now()

