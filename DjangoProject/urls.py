"""
URL configuration for DjangoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .views import *


urlpatterns = [
    path('hcniño/', hcniño_form, name='hcniño_form'),
    path('generate_hc_nino_xml/', generate_hc_niño_xml, name='generate_hc_nino_xml'),
    path('recien-nacido/', recien_nacido_form, name='recien_nacido_form'),
    path('generate_recien_nacido_xml/', generate_recien_nacido_xml, name='generate_recien_nacido_xml'),
    path('carnet-salud/', carnet_salud_form, name='carnet_salud_form'),
    path('generate_carnet_salud_xml/', generate_carnet_salud_xml, name='generate_carnet_salud_xml'),
    path('tutor/', tutor_form, name='tutor_form'),
    path('generate_tutor_xml/', generate_tutor_xml, name='generate_tutor_xml'),
    path('alta-niño/', alta_niño_form, name='alta_niño_form'),
    path('generate_alta_niño_xml/', generate_alta_niño_xml, name='generate_alta_niño_xml'),
    path('datos-madre/', datos_madre_form, name='datos_madre_form'),
    path('generate_datos_madre_xml/', generate_datos_madre_xml, name='generate_datos_madre_xml'),
]




