# TaskVault

TaskVault is a simple, file-based task management system written in Python. It allows users to register, log in, and manage their personal tasks, while providing administrators the ability to view all tasks in the system. The project demonstrates authentication, user management, and CRUD operations for tasks with basic role-based permissions.

## Features

- **User Registration & Login**: Users can create an account and securely log in.
- **Task Management**: Users can:
  - Create new tasks with a title, due date, and description.
  - View their own tasks.
  - Update, reschedule, complete, or delete their own tasks.
- **Role-Based Permissions**:
  - Regular users can only manage their own tasks.
  - Admin users can view all tasks in the system.
- **Persistent Storage**: User and task data are stored in JSON files (`user.json` and `task.json`).

## How It Works

- **Authentication**: The `AuthService` handles signup and login, creating user objects with roles (`user` or `admin`).
- **Task Operations**:
  - Tasks are represented by the `Task` class, which includes information like owner, title, due date, description, status, and timestamps.
  - Task managers (`CreateTaskManager`, `GetTaskManager`, `EditTaskManager`, `ViewTaskManager`) provide interfaces for managing tasks.
- **Permissions**: Custom decorators check user roles against required permissions before allowing actions.

## Example Usage

Below is a typical workflow for a user:

1. **Register a new user**  
2. **Login as the user**
3. **Create a task**
4. **View own tasks**
5. **Update a task**
6. **Mark a task as completed**
7. **Delete a task**
8. **Admin views all tasks**

Example (from `main.py`):

```python
# 1. Register
print(AuthService.signup("JaneDoe", "janedoe@example.com", "SecurePass123!", role="user"))

# 2. Login
user = AuthService.login("janedoe@example.com", "SecurePass123!")

# 3. Create a task
create_task_mgr = CreateTaskManager(user)
create_task_mgr.create_task(
    title="Finish documentation",
    due_date="2025-08-20",
    description="Complete the API documentation for the project."
)

# 4. View tasks
get_task_mgr = GetTaskManager(user)
own_tasks = get_task_mgr.get_own_tasks()
for t in own_tasks:
    print(t.to_dict())
```

## File Structure

- `main.py`: Entry point and example usage.
- `services/auth.py`: Authentication logic.
- `services/user_manage.py`: User management.
- `services/task_manager.py`: Task management services.
- `models/task.py`: Task structure and operations.
- `models/user.py`: User structure.
- `models/permissions.py`: Role-based permissions.
- `core/storage.py`: JSON file storage utilities.
- `core/constants.py`: File path constants.
- `utils/load.py`: Helper for loading JSON files.

## Getting Started

1. Clone the repository.
2. Install Python 3.7+.
3. Run `main.py` to see example usage.

```bash
python main.py
```

## Requirements

- Python 3.7+
- No external dependencies (uses Python standard library)

---

Feel free to modify or extend TaskVault for your own use cases!
