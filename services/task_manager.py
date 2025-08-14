import json
from core.constants import TASK_FILE
from core.decorators import require_permission
from models.task import Task
from utils.load import load_json
from datetime import datetime
from models.user import User

class TaskManager:
    def __init__(self, user):
        self.user = user 
        self.role = user.user.role  # Get role from UserVerification
        self._tasks = None

    def _load_tasks(self):
        if self._tasks is None:
            try:
                task_dicts = load_json(TASK_FILE)
                self._tasks = [Task.from_dict(t) for t in task_dicts]
            except (FileNotFoundError, json.JSONDecodeError):
                return []
        return self._tasks

    def _save_tasks(self, tasks):
        with open(TASK_FILE, "w") as f:
            json.dump([t.to_dict() for t in tasks], f, indent=4)

class CreateTaskManager(TaskManager):
    @require_permission("add_task")
    def create_task(self, title, due_date, description):
        new_task = Task(owner=self.user.to_dict(), title=title, due_date=due_date, task=description)
        tasks = self._load_tasks()
        tasks.append(new_task)
        self._save_tasks(tasks)
        return f"Task '{title}' created successfully"

class GetTaskManager(TaskManager):
    @require_permission("view_own_task")
    def get_own_tasks(self):
        # Use self.user.user.email for filtering
        return [t for t in self._load_tasks() if t.owner["email"] == self.user.user.email]

    @require_permission("view_own_task")
    def get_task_by_id(self, task_id):
        for task in self.get_own_tasks():
            if task.id == task_id:
                return task
        return None

class EditTaskManager(TaskManager):
    @require_permission("mark_as_complete")
    def complete_task(self, task_id):
        tasks = self._load_tasks()
        updated = False
        for task in tasks:
            if task.id == task_id and task.owner["email"] == self.user.user.email:
                task.status = "completed"
                updated = True
                break
        if updated:
            self._save_tasks(tasks)
            return f"Task {task_id} marked as completed"
        return "Task not found or not authorized"

    @require_permission("update_own_task")
    def update_task(self, task_id, title=None, due_date=None, description=None):
        tasks = self._load_tasks()
        for task in tasks:
            if task.id == task_id and task.owner["email"] == self.user.user.email:
                task.title = title or task.title
                task.due_date = due_date or task.due_date
                task.task = description or task.task
                task.updated_at = datetime.now().isoformat()
                self._save_tasks(tasks)
                return f"Task {task_id} updated"
        return "Task not found or not authorized"

    @require_permission("delete_own_task")
    def delete_task(self, task_id):
        tasks = self._load_tasks()
        original_len = len(tasks)
        tasks = [task for task in tasks if not (task.id == task_id and task.owner["email"] == self.user.user.email)]
        if len(tasks) < original_len:
            self._save_tasks(tasks)
            return f"Task {task_id} deleted"
        return "Task not found or not authorized"

    @require_permission("reschedule_own_task")
    def reschedule_task(self, task_id, new_due_date):
        tasks = self._load_tasks()
        for task in tasks:
            if task.id == task_id and task.owner["email"] == self.user.user.email:
                task.due_date=datetime.fromisoformat(new_due_date) if isinstance(new_due_date, str) else new_due_date
                self._save_tasks(tasks)
                return f"Task {task_id} rescheduled"
        return "Task not found or not authorized"

class ViewTaskManager(TaskManager):
    @require_permission("view_admin")
    def get_all_tasks(self):
        return [t.to_dict() for t in self._load_tasks()]