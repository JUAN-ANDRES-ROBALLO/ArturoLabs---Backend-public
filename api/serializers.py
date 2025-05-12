from rest_framework import serializers
from .models import *

class NiñoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Niño
        fields = '__all__'

class TutorPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = TutorPost
        fields = '__all__'


#from rest_framework import serializers
#from .models import IngresoninoPost

#serializador del post ingreso niño
#class IngresoninoPostSerializer(serializers.ModelSerializer):
#    class Meta:
#        model = IngresoninoPost
#        fields = '__all__'
 