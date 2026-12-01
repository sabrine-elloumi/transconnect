import django_filters.rest_framework
from rest_framework import serializers
from ExpeditionApp.models import Expedition



class ExpeditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expedition
        fields = '__all__'
        read_only_fields = ['reference', 'statut', 'created_at', 'updated_at', 'entreprise']
    def validate_poids_kg(self, value):
        if value <= 0:
            raise serializers.ValidationError("Le poids doit être supérieur à zéro.")
        return value
    def validate_entreprise(self, value):
        if not value:
            raise serializers.ValidationError("Une entreprise doit être sélectionnée.")
        return value
