from rest_framework import serializers
from .models import IngresoninoPost

#serializador del post ingreso niño
class IngresoninoPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = IngresoninoPost
        fields = '__all__'
