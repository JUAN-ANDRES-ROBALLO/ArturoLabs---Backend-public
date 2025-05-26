"""ArturoLabsDjango URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
#from django.contrib import admin
from django.urls import path, include
from Parseos import views

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('api/',include("api.urls")),
    path('', include('Parseos.urls')),


]

'''
    #%%
    
    path('api/parse-xml/', views.parse_xml),
    path('api/generate-consultas-vacunas-xml/', views.generate_consultas_vacunas_xml),
    path('api/generate-form-consulta-xml/', views.generate_form_consulta_xml),
    path('api/generate-form-datos-xml/', views.generate_form_datos_xml),
    path('api/generate-form-datos-nino-xml/', views.generate_form_datos_nino_xml),
    path('api/generate-form-madre-xml/', views.generate_form_madre_xml),
    path('api/generate-form-nino-xml/', views.generate_form_nino_xml),
    path('api/generate-form-tutor-xml/', views.generate_form_tutor_xml),
    path('api/generate-portal-tutor-xml/', views.generate_portal_tutor_xml),
    path('api/generate-verificar-2fa-xml/', views.generate_verificar_2fa_xml),
    
    #%%
'''