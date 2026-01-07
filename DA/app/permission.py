from rest_framework.permissions import BasePermission,SAFE_METHODS

class IsShopKeeper_or_Admin(BasePermission):
    def has_permission(self, request, view):
        # GET, HEAD, OPTIONS → sab allowed
        if request.method in SAFE_METHODS:
            return True

        # Baaki (POST, PUT, DELETE) → sirf shopkeeper ya admin
        return request.user.is_authenticated and (
            request.user.role == 'SK' or request.user.role == 'SA'
        )

class ISAdminRole(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'SA'


class IsCustomer(BasePermission):
    """
    Permission: Sirf customer role cart access kar sakta hai.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'C'            
     