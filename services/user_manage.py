from core.decorators import require_permission
from utils.load import load_json
from core.constants import USER_FILE
from models.user import UserVerification
import json

class UserManager:
    
    def __init__(self, user):
        self.role = user.role
        self.user = user
        
    @require_permission("admin")
    def get_all_users(self):
        return self._load_users()

    def _load_users(self):
        user_list = load_json(USER_FILE)
        return [UserVerification.from_dict(u) for u in user_list]

    @require_permission("admin")
    def save_user(self, user_obj):
        users = self._load_users()
        if any(u.email == user_obj.email for u in users):
            raise ValueError(f"UserVerification {user_obj.email} already exists")
        users.append(user_obj)
        with open(USER_FILE, "w") as f:
            json.dump([u.to_dict() for u in users], f, indent=4)
        return f"UserVerification {user_obj.username} saved successfully"

    def find_user_by_email(self, email):
        for user in self._load_users():
            if user.email == email:
                return user
        return None

    def find_user_by_username(self, username):
        for user in self._load_users():
            if user.username == username:
                return user
        return None
