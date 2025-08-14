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
            raise AttributeError("User does not have a 'role' attribute")

        allowed = self.permissions.get(role, [])
        if not allowed:
            raise PermissionDeniedException(f"Role '{role}' does not have any permissions defined")
        return action in allowed or "*" in allowed


def require_permission(action):
    def decorator(method):
        @wraps(method)
        def wrapper(self, *args, **kwargs):
            role = getattr(self, "role", "user")  
            permission_service = PermissionService()

            if not permission_service.has_permission(role, action):
                raise PermissionDeniedException(
                    f"User with role '{role}' does not have permission to perform '{action}'"
                )

            return method(self, *args, **kwargs)

        return wrapper

    return decorator
