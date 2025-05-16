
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

