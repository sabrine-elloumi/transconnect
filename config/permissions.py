from rest_framework import permissions

class IsChargeur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « chargeur »."""
    message = "Réservé aux chargeurs."
    def has_permission(self, request, view):
        return bool(
            request.user and 
            request.user.is_authenticated and 
            request.user.role == 'c'
        )

class IsTransporteur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « transporteur »."""
    message = "Réservé aux transporteurs."
    def has_permission(self, request, view):
        return bool(
            request.user and 
            request.user.is_authenticated and 
            request.user.role == 't' 
        )

class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    """Accès à un objet réservé à l'entreprise propriétaire (ou à un admin)."""
    message = "Vous n'êtes pas propriétaire de cette ressource."
    
    def has_object_permission(self, request, view, obj):
        # 1. Les admins ont tous les droits
        if request.user.role == 'admin': 
            return True
        
       
        user_entreprise = getattr(request.user, 'entreprise', None)
    
        owner_field = getattr(view, 'owner_field', 'entreprise')
        obj_entreprise = getattr(obj, owner_field, None)
        
        return user_entreprise is not None and user_entreprise == obj_entreprise