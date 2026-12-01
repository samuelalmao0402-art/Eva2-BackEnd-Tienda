from rest_framework.permissions import BasePermission

class EsAdministrador(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.is_superuser or user.is_staff:
            return True

        # Validación usando el campo roles del modelo Usuario
        rol = (getattr(user, 'roles', '') or '').strip().lower()
        return 'admin' in rol or 'administrador' in rol


class EsCliente(BasePermission):

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        rol_nombre = (
            getattr(user, 'roles', '').strip().lower()
            if getattr(user, 'roles', None)
            else ''
        )
        
        es_admin = (
            getattr(user, 'is_superuser', False)
            or getattr(user, 'is_staff', False)
            or getattr(user, 'administrador', None) is not None
            or 'admin' in rol_nombre
            or 'administrador' in rol_nombre
        )
        if es_admin:
            return False

        tiene_perfil_cliente = getattr(user, 'cliente', None) is not None
        es_rol_cliente = 'cliente' in rol_nombre

        return tiene_perfil_cliente or es_rol_cliente




