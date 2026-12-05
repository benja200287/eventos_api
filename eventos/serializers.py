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

class InscripcionSerializer(serializers.ModelSerializer):
    evento = serializers.PrimaryKeyRelatedField(queryset=Evento.objects.filter(activo=True))
    correo = serializers.EmailField(write_only=True)

    class Meta:
        model = Inscripcion
        fields = ['id', 'evento', 'nombre', 'evento_nombre', 'correo', 'cantidad', 'creada']

    def validate_cantidad(self, valor):
        if valor < 1 or valor > 10:
            raise serializers.ValidationError("La cantidad debe estar entre 1 y 10.")
        return valor

    def validate(self, datos):
        cantidad = datos.get('cantidad', 1)
        if cantidad > datos['evento'].cupos_disponibles():
            raise serializers.ValidationError("No hay suficientes cupos disponibles para este evento.")
        return datos
    


    