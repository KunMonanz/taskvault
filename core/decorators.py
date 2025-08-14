from functools import wraps
from models.permissions import PERMISSIONS

def require_permission(action):
    def decorator(method):
        @wraps(method)
        def wrapper(self, *args, **kwargs):
            role = getattr(self, "role", "user")
            if not role:
                raise AttributeError("Caller does not have a 'role' attribute")
            allowed = PERMISSIONS.get(role, [])
            if action not in allowed and "*" not in allowed:
                raise PermissionError(
                    f"User with role '{role}' does not have permission to perform '{action}'"
                )
            return method(self, *args, **kwargs)
        return wrapper
    return decorator
