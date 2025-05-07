#from django.urls import path
#from . import views

#urlpatterns = [
#    path("ingresonino/",views.IngresoninoPostCreate.as_view(), name = "ingresonino-view-create")
#]

 
# api/urls.py
from django.urls import path
from .views import NiñoListCreateAPIView

urlpatterns = [
    path('nino/', NiñoListCreateAPIView.as_view()),
]

