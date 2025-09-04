from rest_framework.permissions import BasePermission

class IsValidateur(BasePermission):
    """
    Custom permission to only allow Validateur users.
    """

    def has_permission(self, request, view):
        # Check if the user is authenticated and is a Validateur
        return request.user.is_authenticated and request.user.role == 'Validateur'