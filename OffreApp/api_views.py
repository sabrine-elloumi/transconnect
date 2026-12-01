from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from config.permissions import IsTransporteur, IsOwnerEntrepriseOrAdmin
from .models import Offre
from .serializers import OffreSerializer

class OffreViewSet(viewsets.ModelViewSet):
    queryset = Offre.objects.all().order_by('-created_at')
    serializer_class = OffreSerializer

    owner_field = 'transporteur' 

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), IsTransporteur()]
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        # On vérifie que le véhicule appartient bien à l'entreprise du transporteur
        vehicule = serializer.validated_data.get('vehicule')
        if vehicule and vehicule.entreprise != self.request.user.entreprise:
            from rest_framework.exceptions import ValidationError
            raise ValidationError("Ce véhicule n'appartient pas à votre entreprise.")
            
        serializer.save(transporteur=self.request.user.entreprise)

    def get_queryset(self):
        user = self.request.user
        queryset = Offre.objects.all().order_by('-created_at')
        
        if user.role == 'admin':
            return queryset 
        elif user.role == 't': 
            return queryset.filter(transporteur=user.entreprise)
        elif user.role == 'c': # Chargeur
            return queryset.filter(expedition__entreprise=user.entreprise)
        return queryset.none()