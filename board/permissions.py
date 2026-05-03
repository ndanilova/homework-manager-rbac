# board/permissions.py
from rest_framework import permissions

from .models import AccessRule


class RBACPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            print(f"DEBUG PERM: Access denied for {user}")
            return False

        element_name = getattr(view, 'business_element', None)
        if not element_name:
            return True

        if not user.role:
            print(f"DEBUG PERM: User {user.email} has no role assigned")
            return False

        rule = AccessRule.objects.filter(role=user.role, element__name=element_name).first()

        if not rule:
            print(f"DEBUG PERM: No rule found for {user.role.name} on {element_name}")
            return False

        mapping = {
            'GET': rule.can_read or rule.can_read_all,
            'POST': rule.can_create,
            'PUT': rule.can_update or rule.can_update_all,
            'PATCH': rule.can_update or rule.can_update_all,
            'DELETE': rule.can_delete or rule.can_delete_all,
        }

        result = mapping.get(request.method, False)
        print(f"DEBUG PERM: {user.email} | {element_name} | {request.method} -> {result}")
        return result
