# ✅ views.py adaptado para tu caso: solo parsear XML y devolver JSON

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .Parseo import (
    parse_nino,
    parse_embarazo,
    parse_control_salud,
    parse_vacunas
)
import os
import glob

class ParsearDesdeCI(APIView):
    def get(self, request):
        ci = request.query_params.get("ci")
        if not ci:
            return Response({"error": "CI requerida"}, status=400)

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        base_path = os.path.join(BASE_DIR, "tests")

        funciones = {
            "nino": parse_nino,
            "embarazo": parse_embarazo,
            "control": parse_control_salud,
            "vacunas": parse_vacunas,
        }

        resultados = {}

        for tipo, parser_func in funciones.items():
            patron = os.path.join(base_path, f"{tipo}_{ci}_*.xml")
            archivos = glob.glob(patron)
            resultados[tipo] = []

            if not archivos:
                resultados[tipo].append(f"No se encontraron archivos para {tipo}_{ci}_*.xml")
                continue

            for archivo in archivos:
                try:
                    obj = parser_func(archivo)
                    resultados[tipo].append(obj.to_dict())
                except Exception as e:
                    resultados[tipo].append({
                        "archivo": os.path.basename(archivo),
                        "error": str(e)
                    })

        return Response(resultados, status=200)
