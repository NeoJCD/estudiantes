from rest_framework import serializers
from .models import Estudiante

class EstudianteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estudiante
        fields = '__all__'

    def validate_ciudad(self, value):
        ciudad_input = value.lower().strip()
        
        ciudades_permitidas = ['maracay', 'turmero', 'palo negro', 'san mateo']
        ciudades_prohibidas = ['la victoria', 'cagua', 'villa de cura', 'el consejo']

        if ciudad_input in ciudades_prohibidas:
            raise serializers.ValidationError(f"Ingreso no permitido para estudiantes de {value}.")
        
        if ciudad_input not in ciudades_permitidas:
            raise serializers.ValidationError("Ciudad fuera del rango permitido.")

        return value