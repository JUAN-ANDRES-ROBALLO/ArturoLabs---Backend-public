from django.shortcuts import render
from rest_framework import generics
from .models import IngresoninoPost
from .serializers import IngresoninoPostSerializer

#viewset del ingresoniño
class IngresoninoPostCreate(generics.ListCreateAPIView):
    queryset = IngresoninoPost.objects.all()
    serializer_class = IngresoninoPostSerializer

# Create your views here.
