from functools import wraps
from models.permissions import PERMISSIONS


class PermissionDeniedException(Exception):
    pass


class PermissionService:
    """ A service to handle permission checks """

    def __init__(self, permissions=PERMISSIONS):
        self.permissions = permissions

    def has_permission(self, role, action):
        if not role:
            raise AttributeError("Caller does not have a 'role' attribute")

        allowed = self.permissions.get(role, [])
        # Check if the action is in allowed actions or if '*' is present
        return action in allowed or "*" in allowed


def require_permission(action):
    def decorator(method):
        @wraps(method)
        def wrapper(self, *args, **kwargs):
            role = getattr(self, "role", "user")  # Default role is 'user' if not set
            permission_service = PermissionService()

            # Perform permission check
            if not permission_service.has_permission(role, action):
                raise PermissionDeniedException(
                    f"UserVerification with role '{role}' does not have permission to perform '{action}'"
                )

            return method(self, *args, **kwargs)

        return wrapper

    return decorator
