from rest_framework import serializers
from .models import Evento, Inscripcion

class EventoSerializer(serializers.ModelSerializer):
    cupos_disponibles = serializers.ReadOnlyField()

    class Meta:
        model = Evento
        fields = ['id', 'nombre', 'descripcion', 'fecha', 'lugar', 'valor', 'cupos', 'activo', 'cupos_disponibles']

    def validate_cupos(self, value):
        if value < 1:
            raise serializers.ValidationError("Debe tener al menos 1 cupo.")
        return value

    
    