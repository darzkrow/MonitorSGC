from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrSuperuser(BasePermission):
    """
    Permite acceso solo a Administradores o Superusuarios.
    """
    def has_permission(self, request, view):
        return request.user.is_superuser or request.user.role == 'ADMINISTRATOR'

class IsTechnicianOrHigher(BasePermission):
    """
    Permite acceso a Técnicos, Administradores y Superusuarios.
    """
    def has_permission(self, request, view):
        return request.user.is_superuser or request.user.role in ['TECHNICIAN', 'ADMINISTRATOR']

class IsAnalystReadOnly(BasePermission):
    """
    Permite acceso de solo lectura (GET, HEAD, OPTIONS) a cualquier usuario autenticado,
    incluyendo Analistas.
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated
        # Para métodos no seguros (POST, PUT, DELETE), se aplican permisos más estrictos.
        # Por ejemplo, solo permitir a técnicos o administradores.
        return request.user.is_superuser or request.user.role in ['TECHNICIAN', 'ADMINISTRATOR']
