#from django.shortcuts import render
#from rest_framework import generics
#from .models import IngresoninoPost
#from .serializers import IngresoninoPostSerializer

#viewset del ingresoniño
#class IngresoninoPostCreate(generics.ListCreateAPIView):
#    queryset = IngresoninoPost.objects.all()
#    serializer_class = IngresoninoPostSerializer

# Create your views here.

 
from rest_framework import generics
from .models import Niño
from .serializers import NiñoSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404

class NiñoListCreateAPIView(generics.ListCreateAPIView):
    queryset = Niño.objects.all()
    serializer_class = NiñoSerializer


@api_view(['GET'])
def obtener_nino_por_ci(request, ci):
    nino = get_object_or_404(Niño, CI=ci)
    serializer = NiñoSerializer(nino)
    return Response(serializer.data)
   
