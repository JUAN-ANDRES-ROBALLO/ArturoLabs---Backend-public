from django.urls import path
from . import views

urlpatterns = [
    path("ingresonino/",views.IngresoninoPostCreate.as_view(), name = "ingresonino-view-create")
]