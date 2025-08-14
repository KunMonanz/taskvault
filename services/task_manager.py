import json
from core.constants import TASK_FILE
from core.decorators import require_permission
from models.task import Task
from utils.load import load_json
from datetime import datetime


def _load_tasks():
    try:
        task_dicts = load_json(TASK_FILE)
        return [Task.from_dict(t) for t in task_dicts]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def _save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=4)


class TaskManager:
    def __init__(self, user):
        self.user = user
        self.role = user.role

    @require_permission("add_task")
    def create_task(self, title, due_date, description):
        new_task = Task(owner=self.user, title=title, due_date=due_date, task=description)
        tasks = _load_tasks()
        tasks.append(new_task)
        _save_tasks(tasks)
        return f"Task '{title}' created successfully"

    @require_permission("view_own_task")
    def get_own_tasks(self):
        return [t for t in _load_tasks() if t.owner["email"] == self.user.email]

    @require_permission("view_own_task")
    def get_task_by_id(self, task_id):
        for task in self.get_own_tasks():
            if task.id == task_id:
                return task
        return None

    @require_permission("mark_as_complete")
    def complete_task(self, task_id):
        tasks = _load_tasks()
        updated = False
        for task in tasks:
            if task.id == task_id and task.owner["email"] == self.user.email:
                task.mark_as_completed()
                updated = True
                break
        if updated:
            _save_tasks(tasks)
            return f"Task {task_id} marked as completed"
        return "Task not found or not authorized"

    @require_permission("update_own_task")
    def update_task(self, task_id, title=None, due_date=None, description=None):
        tasks = _load_tasks()
        for task in tasks:
            if task.id == task_id and task.owner["email"] == self.user.email:
                task.update_own_task(
                    new_title=title or task.title,
                    new_due_date=due_date or task.due_date,
                    new_task=description or task.task
                )
                _save_tasks(tasks)
                return f"Task {task_id} updated"
        return "Task not found or not authorized"

    @require_permission("delete_own_task")
    def delete_task(self, task_id):
        tasks = _load_tasks()
        original_len = len(tasks)
        tasks = [task for task in tasks if not (task.id == task_id and task.owner["email"] == self.user.email)]
        if len(tasks) < original_len:
            _save_tasks(tasks)
            return f"Task {task_id} deleted"
        return "Task not found or not authorized"

    @require_permission("reschedule_own_task")
    def reschedule_task(self, task_id, new_due_date):
        tasks = _load_tasks()
        for task in tasks:
            if task.id == task_id and task.owner["email"] == self.user.email:
                task.reschedule_own_task(new_due_date=datetime.fromisoformat(new_due_date))
                _save_tasks(tasks)
                return f"Task {task_id} rescheduled"
        return "Task not found or not authorized"
    
    @require_permission("view_admin")
    def get_all_tasks(self):
        return [t.view_admin() for t in _load_tasks()]

