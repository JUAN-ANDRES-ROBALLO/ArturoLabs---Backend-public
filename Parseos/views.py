from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .Parseo import parse_nino, parse_embarazo, parse_control_salud, parse_vacunas
from .models import Nino, Embarazo, ControlDeSalud, Vacunas
from .serializers import NinoSerializer, EmbarazoSerializer, ControlDeSaludSerializer, VacunasSerializer
import os

class ParsearDesdeCI(APIView):
    def get(self, request):
        ci = request.query_params.get("ci")
        if not ci:
            return Response({"error": "CI requerida"}, status=400)

        base_path = "./tests/"
        nombres = {
            "nino": parse_nino,
            "embarazo": parse_embarazo,
            "control": parse_control_salud,
            "vacunas": parse_vacunas,
        }
        modelos = {
            "nino": (Nino, NinoSerializer),
            "embarazo": (Embarazo, EmbarazoSerializer),
            "control": (ControlDeSalud, ControlDeSaludSerializer),
            "vacunas": (Vacunas, VacunasSerializer),
        }

        resultados = {}

        for key, parser_func in nombres.items():
            ruta = os.path.join(base_path, f"{key}_{ci}.xml")
            if not os.path.exists(ruta):
                resultados[key] = f"{key}_{ci}.xml no encontrado"
                continue

            try:
                obj = parser_func(ruta)
                modelo, serializer_class = modelos[key]
                serializer = serializer_class(data=obj.to_dict())
                if serializer.is_valid():
                    serializer.save()
                    resultados[key] = serializer.data
                else:
                    resultados[key] = serializer.errors
            except Exception as e:
                resultados[key] = f"Error procesando {key}: {str(e)}"

        return Response(resultados, status=200)
    def post(self, request):
        ci = request.data.get("ci")
        if not ci:
            return Response({"error": "CI requerida"}, status=400)
        
        base_path = "./tests/"
        nombres = {
            "nino": parse_nino,
            "embarazo": parse_embarazo,
            "control": parse_control_salud,
            "vacunas": parse_vacunas,
        }
        modelos = {
            "nino": (Nino, NinoSerializer),
            "embarazo": (Embarazo, EmbarazoSerializer),
            "control": (ControlDeSalud, ControlDeSaludSerializer),
            "vacunas": (Vacunas, VacunasSerializer),
        }

        resultados = {}

        for key, parser_func in nombres.items():
            ruta = os.path.join(base_path, f"{key}_{ci}.xml")
            if not os.path.exists(ruta):
                resultados[key] = f"{key}_{ci}.xml no encontrado"
                continue

            try:
                obj = parser_func(ruta)
                modelo, serializer_class = modelos[key]
                serializer = serializer_class(data=obj.to_dict())
                if serializer.is_valid():
                    serializer.save()
                    resultados[key] = serializer.data
                else:
                    resultados[key] = serializer.errors
            except Exception as e:
                resultados[key] = f"Error procesando {key}: {str(e)}"

        return Response(resultados, status=200)