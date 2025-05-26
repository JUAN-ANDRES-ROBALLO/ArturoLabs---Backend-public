from django.urls import path
from .views import GenerateXMLView, ParseXMLView

urlpatterns = [
    path('api/generate/<str:root_tag>/', GenerateXMLView.as_view(), name='generate-xml'),
    path('api/parse/', ParseXMLView.as_view(), name='parse-xml'),
]