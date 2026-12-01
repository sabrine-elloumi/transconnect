from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from config.permissions import IsChargeur, IsOwnerEntrepriseOrAdmin
from .models import Expedition
from .serializers import ExpeditionSerializer

class ExpeditionViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all().order_by('-created_at')
    serializer_class = ExpeditionSerializer

    def get_permissions(self):
        
        if self.action == 'create':
            return [IsAuthenticated(), IsChargeur()]
        
        
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerEntrepriseOrAdmin()]
            
       
        return [IsAuthenticated()]
    
    def perform_create(self, serializer):
        
        serializer.save(entreprise=self.request.user.entreprise)