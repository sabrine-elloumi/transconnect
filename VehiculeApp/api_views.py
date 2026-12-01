from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from config.permissions import IsTransporteur, IsOwnerEntrepriseOrAdmin
from .models import Vehicule
from .serializers import VehiculeSerializer

class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = Vehicule.objects.all().order_by('-created_at')
    serializer_class = VehiculeSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), IsTransporteur()]
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(entreprise=self.request.user.entreprise)