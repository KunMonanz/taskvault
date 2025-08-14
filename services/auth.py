from models.user import User,Admin, UserVerification
from core.constants import USER_FILE
import json


class AuthService:
    @staticmethod
    def _load_users():
        try:
            with open(USER_FILE, "r") as f:
                return [User.from_dict(u) for u in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    @staticmethod
    def _save_users(users):
        with open(USER_FILE, "w") as f:
            json.dump([u.to_dict() for u in users], f, indent=2)

    @staticmethod
    def signup(username: str, email: str, password: str, role="user"):
        users = AuthService._load_users()
        if any(u.email == email for u in users):
            raise ValueError(f"Email {email} already in use")

        if role == "admin":
            from models.user import AdminUserVerification
            new_user = AdminUserVerification(username, email, password)
            dict_user = User(new_user)
        else:
            new_user = UserVerification(username, email, password)
            dict_user = Admin(new_user)

        users.append(dict_user)
        AuthService._save_users(users)
        return f"User {username} registered successfully"

    @staticmethod
    def login(email: str, password: str):
        users = AuthService._load_users()
        for user in users:
            if user.email == email and user.verify_password(password):
                return user
        raise ValueError("Invalid email or password")
