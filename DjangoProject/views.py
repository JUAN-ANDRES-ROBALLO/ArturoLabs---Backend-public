import os
from django.shortcuts import render
from django.http import HttpResponse
import xml.etree.ElementTree as ET
from django.utils.timezone import now

def hcniño_form(request):
    return render(request, 'hcniño.html')

def generate_hc_niño_xml(request):
    if request.method == 'POST':
        root = ET.Element("HCNiño")
        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                ET.SubElement(root, key).text = value

        # Serializar el XML
        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        # Ruta donde se guarda
        timestamp = now().strftime("%Y%m%d_%H%M%S")
        filename = f"hc_nino_{timestamp}.xml"
        output_dir = os.path.join("media", "xmls")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        # Guardar el archivo en el servidor
        with open(output_path, 'wb') as f:
            f.write(xml_string)

        return HttpResponse(f"XML guardado en el servidor como {filename}")

    return HttpResponse("Only POST method is supported.", status=405)


def recien_nacido_form(request):
    return render(request, 'formulariodatosdelreciennacido.html')  # Usá este nombre para tu template


def generate_recien_nacido_xml(request):
    if request.method == 'POST':
        root = ET.Element("FormularioRecienNacido")

        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                ET.SubElement(root, key).text = value

        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        # Guardar en media/xmls/
        timestamp = now().strftime("%Y%m%d_%H%M%S")
        filename = f"recien_nacido_{timestamp}.xml"
        output_dir = os.path.join("media", "xmls")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'wb') as f:
            f.write(xml_string)

        return HttpResponse(f"XML guardado como {filename}")

    return HttpResponse("Only POST method is supported.", status=405)


def carnet_salud_form(request):
    return render(request, 'formulariodatosdelniño.html')


def generate_carnet_salud_xml(request):
    if request.method == 'POST':
        root = ET.Element("CarnetSaludNiño")

        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                ET.SubElement(root, key).text = value

        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        timestamp = now().strftime("%Y%m%d_%H%M%S")
        filename = f"carnet_salud_{timestamp}.xml"
        output_dir = os.path.join("media", "xmls")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'wb') as f:
            f.write(xml_string)

        return HttpResponse(f"XML guardado como {filename}")

    return HttpResponse("Only POST method is supported.", status=405)


def tutor_form(request):
    return render(request, 'formingresotutor.html')


def generate_tutor_xml(request):
    if request.method == 'POST':
        root = ET.Element("AltaTutor")

        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                ET.SubElement(root, key).text = value

        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        timestamp = now().strftime("%Y%m%d_%H%M%S")
        filename = f"tutor_{timestamp}.xml"
        output_dir = os.path.join("media", "xmls")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'wb') as f:
            f.write(xml_string)

        return HttpResponse(f"XML guardado como {filename}")

    return HttpResponse("Only POST method is supported.", status=405)


def alta_niño_form(request):
    return render(request, 'formingresoniño.html')


def generate_alta_niño_xml(request):
    if request.method == 'POST':
        root = ET.Element("AltaNiño")

        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                ET.SubElement(root, key).text = value

        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        timestamp = now().strftime("%Y%m%d_%H%M%S")
        filename = f"alta_nino_{timestamp}.xml"
        output_dir = os.path.join("media", "xmls")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'wb') as f:
            f.write(xml_string)

        return HttpResponse(f"XML guardado como {filename}")

    return HttpResponse("Only POST method is supported.", status=405)


def datos_madre_form(request):
    return render(request, 'Datos de la madre.html')


def generate_datos_madre_xml(request):
    if request.method == 'POST':
        import os
        import xml.etree.ElementTree as ET
        from django.utils.timezone import now

        root = ET.Element("DatosMadre")

        for key, value in request.POST.items():
            if key != 'csrfmiddlewaretoken':
                ET.SubElement(root, key).text = value

        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        timestamp = now().strftime("%Y%m%d_%H%M%S")
        filename = f"datos_madre_{timestamp}.xml"
        output_dir = os.path.join("media", "xmls")
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, filename)

        with open(output_path, 'wb') as f:
            f.write(xml_string)

        return HttpResponse(f"XML guardado como {filename}")

    return HttpResponse("Only POST method is supported.", status=405)
