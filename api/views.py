
from rest_framework import generics
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404

class NiñoListCreateAPIView(generics.ListCreateAPIView):
    queryset = Niño.objects.all()
    serializer_class = NiñoSerializer

@api_view(['GET'])
def obtener_nino_por_ci(request, ci):
    nino = get_object_or_404(Niño, ci=ci)
    serializer = NiñoSerializer(nino)
    return Response(serializer.data)


class TutorPostListCreateAPIView(generics.ListCreateAPIView):
    queryset = TutorPost.objects.all()
    serializer_class = TutorPostSerializer


    def create(self, request, *args, **kwargs):
        print("Datos recibidos:", request.data)  # DEBUG
        return super().create(request, *args, **kwargs)

@api_view(['GET'])
def obtener_tutor_por_ci(request, ci):
    tutor = get_object_or_404(TutorPost, CI=ci)
    serializer = TutorPostSerializer(tutor)
    return Response(serializer.data)


class AutenticacionAPIView(generics.ListCreateAPIView):
    queryset = Autenticacion.objects.all()
    serializer_class = AutenticacionSerializer

@api_view(['GET'])
def obtener_autenticacion_por_ci(request, ci):
    autenticacion = get_object_or_404(Autenticacion, tutorci=ci)
    serializer = AutenticacionSerializer(autenticacion)
    return Response(serializer.data)

