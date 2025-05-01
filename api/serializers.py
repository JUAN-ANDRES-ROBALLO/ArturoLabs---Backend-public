from rest_framework import serializers
from .models import IngresoninoPost


class IngresoninoPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = IngresoninoPost
        fields = ["id", "nombre", "apellido", "sexo", "fechanacimiento", "CI", "Nacionalidad", "TutorCI"]
