#from django.urls import path
#from . import views

#urlpatterns = [
#    path("ingresonino/",views.IngresoninoPostCreate.as_view(), name = "ingresonino-view-create")
#]

 
# api/urls.py
from django.urls import path
from .views import NiñoListCreateAPIView, obtener_nino_por_ci
from .views import TutorPostListCreateAPIView, obtener_tutor_por_ci


urlpatterns = [
    path('nino/', NiñoListCreateAPIView.as_view(), name='nino-list-create'),
    path('nino/<int:ci>', obtener_nino_por_ci, name='nino-get-by-ci'),

    path('tutor/', TutorPostListCreateAPIView.as_view(), name='tutor-list-create'),
    path('tutor/<int:ci>', obtener_tutor_por_ci, name='tutor-get-by-ci'),
    

]
