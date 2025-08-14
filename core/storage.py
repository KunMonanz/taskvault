import json
from models.task import Task
from utils.load import load_json
from core.constants import USER_FILE, TASK_FILE

def generate_task_id():
    tasks_id = []
    try:
        with open(TASK_FILE, 'r') as file:
            tasks = json.load(file)
            for task in tasks:
                tasks_id.append(task['task_id'])
    except (FileNotFoundError, json.JSONDecodeError):
        pass

    if not tasks_id:
        return 1
    return max(tasks_id) + 1

def save_user(user_obj):
    new_user = user_obj.to_dict()
    users = []
    try:
        with open(USER_FILE, 'r') as file:
            users = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    users.append(new_user)
    with open(USER_FILE, 'w') as file:
        json.dump(users, file, indent=4)
    return f"UserVerification {new_user['username']} created successfully"

def load_tasks():
    task_dicts = load_json(TASK_FILE)
    return [Task.from_dict(t) for t in task_dicts]

def save_task(task_obj):
    new_task = task_obj.to_dict()
    tasks = []
    try:
        with open(TASK_FILE, 'r') as file:
            tasks = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    tasks.append(new_task)
    with open(TASK_FILE, 'w') as file:
        json.dump(tasks, file, indent=4)
    return f"Task '{new_task['title']}' saved successfully for user {new_task['owner']['username']}"

