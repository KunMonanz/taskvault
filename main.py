if __name__ == "__main__":
    from models.user import UserVerification, AdminUserVerification
    from services.task_manager import TaskManager
    from services.auth import AuthService

    admin = AdminUserVerification("Alice Admin", "alice.admin@example.com", "AdminPass123!")
    user = UserVerification("Charlie UserVerification", "charlie.user@example.com", "UserPass456!")

    AuthService.signup("Alice Admin", "alice.admin@example.com", "AdminPass123!", role="admin")
    AuthService.signup("Charlie UserVerification", "charlie.user@example.com", "UserPass456!")

    admin_tm = TaskManager(admin)
    user_tm = TaskManager(user)

    # --- UserVerification creates a task ---
    print("\n👷 Charlie creates a task:")
    print(user_tm.create_task(
        title="Buy groceries",
        due_date="2025-08-01",
        description="Milk, bread, eggs."
    ))

    # --- Charlie views own tasks ---
    print("\n📋 Charlie's own tasks:")
    for t in user_tm.get_own_tasks():
        print(t.view_own_task())

    # --- Admin views all tasks ---
    print("\n👀 Alice (admin) views all tasks:")
    for t in admin_tm.get_all_tasks():
        print(t)
