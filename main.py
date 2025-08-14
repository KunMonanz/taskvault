from services.auth import AuthService
from services.user_manage import UserManager
from services.task_manager import (
    CreateTaskManager,
    GetTaskManager,
    EditTaskManager,
    ViewTaskManager
)
from models.user import UserVerification, User
from models.task import Task

def main():
    # 1. Register a new user
    try:
        print(AuthService.signup("JaneDoe", "janedoe@example.com", "SecurePass123!", role="user"))
    except Exception as e:
        print(e)

    # 2. Login as the new user
    try:
        user = AuthService.login("janedoe@example.com", "SecurePass123!")
        print(f"Logged in as: {user.username}")
    except Exception as e:
        print(e)
        return

    # 3. Create a task for the user
    user = User(user)
    create_task_mgr = CreateTaskManager(user)
    print(create_task_mgr.create_task(
        title="Finish documentation",
        due_date="2025-08-20",
        description="Complete the API documentation for the project."
    ))

    # 4. View own tasks
    get_task_mgr = GetTaskManager(user)
    own_tasks = get_task_mgr.get_own_tasks()
    print("Own tasks:")
    for t in own_tasks:
        print(t.to_dict())

    # 5. Update a task
    if own_tasks:
        task_id = own_tasks[0].id
        edit_task_mgr = EditTaskManager(user)
        print(edit_task_mgr.update_task(
            task_id=task_id,
            title="Finish API docs",
            due_date="2025-08-21",
            description="Update and finalize the API documentation."
        ))

        # 6. Mark the task as completed
        print(edit_task_mgr.complete_task(task_id))

        # 7. Delete the task
        print(edit_task_mgr.delete_task(task_id))

    # 8. Admin views all tasks
    try:
        admin_user = AuthService.login("No1admin@example.com", "adminpassword")  # Use correct admin password
        view_task_mgr = ViewTaskManager(admin_user)
        print("All tasks (admin view):")
        for t in view_task_mgr.get_all_tasks():
            print(t)
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()