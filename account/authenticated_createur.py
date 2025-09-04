from rest_framework.permissions import BasePermission

class IsCreateur(BasePermission):
    """
    Custom permission to only allow Createur users.
    """

    def has_permission(self, request, view):
        # Check if the user is authenticated and is a Createur
        return request.user.is_authenticated and request.user.role == 'Createur'


