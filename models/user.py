from email.utils import parseaddr
from utils.security import hash_password, verify_password
import re

class ValidationError(Exception):
    def __init__(self, errors):
        super().__init__("Validation failed")
        self.errors = errors

    def __str__(self):
        return "\n".join(f"- {msg}" for msg in self.errors)


class UserVerification:
    def __init__(self, username, email, raw_password, role="user"):
        self.username = username
        self.role = role
        self._email = None
        self._password_hash = None

        errors = []
        try:
            self.email = email
        except ValueError as e:
            errors.append(str(e))
        try:
            self.set_password(raw_password)
        except ValueError as e:
            errors.append(str(e))

        if errors:
            raise ValidationError(errors)

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        real_email = parseaddr(value)[1]
        if "@" not in real_email or "." not in real_email:
            raise ValueError("Invalid email address.")
        self._email = real_email

    def set_password(self, raw_password):
        pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&]).{8,}$"
        if not re.match(pattern, raw_password):
            raise ValueError("Password must be at least 8 characters and include uppercase, lowercase, digit, and special character.")
        self._password_hash = hash_password(raw_password)

    def verify_password(self, raw_password):
        return verify_password(raw_password, self._password_hash)


class AdminUserVerification(UserVerification):
    def __init__(self, username, email, password):
        super().__init__(username, email, password, role="admin")


class User:
    def __init__(self, user: UserVerification):
        self.user = user

    def to_dict(self, mask_password=False):
        return {
            "username": self.user.username,
            "email": self.user.email,
            "password": "<hidden>" if mask_password else self.user._password_hash,
            "role": self.user.role
        }

    @classmethod
    def from_dict(cls, data):
        if data.get("role") == "admin":
            user = AdminUserVerification.__new__(AdminUserVerification)
            user.username = data["username"]
            user.email = data["email"]
            user._password_hash = data["password"]
            user.role = data.get("role", "admin")
            return user
        else:
            user = UserVerification.__new__(UserVerification)
            if "role" not in data:
                data["role"] = "user"
            user.username = data["username"]
            user.email = data["email"]
            user._password_hash = data["password"]
            user.role = data.get("role", "user")
            return user


class Admin(User):
    def __init__(self, user):
        super().__init__(user)

    def to_dict(self, mask_password=False):
        return super().to_dict(mask_password)

    @classmethod
    def from_dict(cls, data):
        return User.from_dict(data)