from rest_framework import status
from rest_framework import generics
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.utils.crypto import get_random_string
from .models import Tutor
from .serializers import TutorPostSerializer
from .models import Autenticacion 
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json
import matplotlib.pyplot as plt
import io
import base64


class NiñoListCreateAPIView(generics.ListCreateAPIView):
    queryset = Niño.objects.all()
    serializer_class = NiñoSerializer

@api_view(['GET'])
def obtener_nino_por_ci(request, ci):
    nino = get_object_or_404(Niño, ci=ci)
    serializer = NiñoSerializer(nino)
    return Response(serializer.data)


class TutorPostListCreateAPIView(generics.ListCreateAPIView):
    queryset = Tutor.objects.all()
    serializer_class = TutorPostSerializer

    def create(self, request, *args, **kwargs):
        try:
            print("Datos recibidos:", request.data)
            response = super().create(request, *args, **kwargs)

            email = request.data.get('email', '').lower()
            tutor = Tutor.objects.filter(email=email).first()


            # Generar el código 2FA
            codigo_2fa = get_random_string(length=6, allowed_chars='0123456789')
            tutor.codigo_2fa = codigo_2fa
            tutor.verificado = False
            tutor.save()

            # Enviar correo con el código de verificación
            send_mail(
                'Verificación de tu cuenta - Código 2FA',
                f'Tu código de verificación es: {codigo_2fa}',
                'no-reply@tu-proyecto.com',
                [tutor.email],
                fail_silently=False,
            )
            print("Correo de verificación enviado.")
            return response

        except Exception as e:
            print("Error al registrar el tutor:", str(e))
            return Response({"message": "Error al registrar al tutor", "error": str(e)}, status=500)
        
@api_view(['POST'])
def verificar_codigo_2fa(request):
    email = request.data.get('email')
    codigo = request.data.get('codigo')

    try:
        tutor = Tutor.objects.get(email=email)  
    except Tutor.DoesNotExist:
        return Response({'message': 'Tutor no encontrado'}, status=404)
    except Tutor.MultipleObjectsReturned:
        return Response({'message': 'Hay más de un tutor con ese email'}, status=400)

    if tutor.codigo_2fa == codigo:
        tutor.verificado = True
        tutor.save()
        return Response({'message': 'Cuenta verificada correctamente.'})
    else:
        return Response({'message': 'Código incorrecto'}, status=400)



@api_view(['GET'])
def obtener_tutor_por_ci(request, ci):
    tutor = get_object_or_404(Tutor, CI=ci)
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


@csrf_exempt
@require_POST
def login_tutor(request):
    try:
        data = json.loads(request.body)
        ci = data.get('ci')
        password = data.get('password')

        if not ci or not password:
            return JsonResponse({'error': 'Cédula y contraseña requeridas'}, status=400)

        auth = Autenticacion.objects.filter(tutorci=ci, password=password).first()

        if auth:
            return JsonResponse({'success': True, 'message': 'Inicio de sesión exitoso'})
        else:
            return JsonResponse({'success': False, 'message': 'Cédula o contraseña incorrecta'}, status=401)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


class ControlByCIView(APIView):
    def get(self, request, ci, format=None):
        try:
            # Retrieve all controls for the given CI
            controls = Control.objects.filter(ci=ci).order_by('fecha')
            if not controls.exists():
                return Response({"message": "No data found for the given CI."}, status=status.HTTP_404_NOT_FOUND)

            serializer = ControlSerializer(controls, many=True)

            # Prepare data for plotting
            fechas = [control.fecha for control in controls]
            edades = []
            imc_values = []

            for control in controls:
                try:
                    edades.append(int(control.edad))
                except ValueError:
                    edades.append(0)

                try:
                    peso = float(control.peso) if control.peso is not None else 0.0
                    talla_cm = float(control.talla) if control.talla is not None else 0.0
                    talla_m = talla_cm / 100

                    if talla_m != 0:
                        imc_values.append(round(peso / (talla_m * talla_m), 2))
                    else:
                        imc_values.append(None)
                except (ValueError, TypeError):
                    imc_values.append(None)

            # Filter out None values before plotting if necessary, 
            # or ensure matplotlib can handle them
            valid_data = [(e, i) for e, i in zip(edades, imc_values) if e is not None and i is not None]
            if not valid_data:
                return Response({"message": "No valid data for plotting IMC/Edad."}, status=status.HTTP_200_OK)

            edades_plot, imc_values_plot = zip(*valid_data)


            # Generate the plot
            plt.figure(figsize=(10, 6))
            plt.plot(edades_plot, imc_values_plot, marker='o', linestyle='-')
            plt.title(f'IMC vs. Edad for CI: {ci}')
            plt.xlabel('Edad')
            plt.ylabel('IMC')
            plt.grid(True)
            plt.tight_layout()

            # Save plot to a BytesIO object
            buffer = io.BytesIO()
            plt.savefig(buffer, format='jpg')
            buffer.seek(0)
            plt.close() # Close the plot to free up memory

            # Encode the image to base64
            image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')

            return Response({
                "data": serializer.data,
                "imc_edad_graph": f"data:image/jpeg;base64,{image_base64}"
            }, status=status.HTTP_200_OK)

        except Control.DoesNotExist:
            return Response({"message": "Control not found."}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
			
class EstaturaByCIView(APIView):
    def get(self, request, ci, format=None):
        try:
            controls = Control.objects.filter(ci=ci).order_by('fecha')
            if not controls.exists():
                return Response({"message": "No data found for the given CI."}, status=status.HTTP_404_NOT_FOUND)

            serializer = ControlSerializer(controls, many=True)

            edades = []
            estaturas = []

            for control in controls:
                try:
                    edades.append(int(control.edad))
                except ValueError:
                    edades.append(0)

                try:
                    talla_cm = float(control.talla) if control.talla is not None else 0.0
                    estaturas.append(talla_cm)
                except (ValueError, TypeError):
                    estaturas.append(None)

            valid_data = [(e, t) for e, t in zip(edades, estaturas) if e is not None and t is not None]
            if not valid_data:
                return Response({"message": "No valid data for plotting Estatura/Edad."}, status=status.HTTP_200_OK)

            edades_plot, estaturas_plot = zip(*valid_data)

            plt.figure(figsize=(10, 6))
            plt.plot(edades_plot, estaturas_plot, marker='o', linestyle='-', color='blue', label='Estatura real')

            plt.title(f'Estatura vs. Edad para CI: {ci}')
            plt.xlabel('Edad (años)')
            plt.ylabel('Estatura (cm)')
            plt.grid(True)
            plt.legend()
            plt.tight_layout()

            buffer = io.BytesIO()
            plt.savefig(buffer, format='jpg')
            buffer.seek(0)
            plt.close()

            image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')

            return Response({
                "data": serializer.data,
                "talla_edad_graph": f"data:image/jpeg;base64,{image_base64}"
            }, status=status.HTTP_200_OK)

        except Control.DoesNotExist:
            return Response({"message": "Control not found."}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

