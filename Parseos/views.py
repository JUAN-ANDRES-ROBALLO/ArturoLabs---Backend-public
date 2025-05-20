
from django.http import JsonResponse, HttpResponse
import xml.etree.ElementTree as ET

def parse_xml(request):
    if request.method != 'POST':
        return HttpResponse("Solo POST permitido", status=405)

    try:
        root = ET.fromstring(request.body)

        def to_dict(elem):
            return {child.tag: to_dict(child) if list(child) else child.text for child in elem}

        data = {root.tag: to_dict(root)}
        return JsonResponse(data)

    except ET.ParseError as e:
        return HttpResponse(f"Invalid XML: {str(e)}", status=400)

def generate_xml(request):
    if request.method == 'POST':
        # Create root of the XML
        root = ET.Element("HCNiño")

        # Create child elements from POST data
        for key, value in request.POST.items():
            child = ET.SubElement(root, key)
            child.text = value

        # Generate XML string
        xml_string = ET.tostring(root, encoding='utf-8', method='xml')

        # Return as downloadable XML file
        response = HttpResponse(xml_string, content_type='application/xml')
        response['Content-Disposition'] = 'attachment; filename="hc_nino.xml"'
        return response
    else:
        return HttpResponse("Only POST method is supported.", status=405)


    ###############