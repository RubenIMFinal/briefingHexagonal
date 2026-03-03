from django.shortcuts import render

# Create your views here.
import requests
from django.http import JsonResponse
import os

# Tomamos la URL del provider desde variable de entorno
PROVIDER_URL = os.getenv("PROVIDER_URL", "http://provider:8000")  #toma la URL del Provider desde .env o usa http://provider:8000 por defecto.

def get_hotels(request):
    try:
        response = requests.get(f"{PROVIDER_URL}/hotels")  #hace la llamada HTTP al Provider /hotels.
        response.raise_for_status()  # lanza error si Provider devuelve error
        data = response.json()
        return JsonResponse(data, safe=False)  # devolvemos JSON limpio al cliente
    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": "Cannot reach provider", "details": str(e)}, status=503) #En caso de error → devuelve HTTP 503 con un mensaje.
    
    
#Vista get_hotel_deatil:
def get_hotel_detail(request, hotel_id): #hotel_id: Django extrae el id desde la URL: /hotels/hotel_001.
    """
    Llama al Provider para obtener los detalles de un hotel específico.
    """
    try:
        response = requests.get(f"{PROVIDER_URL}/hotels/{hotel_id}") #llama al Provider API.
        response.raise_for_status()  # Si Provider devuelve error, lanza excepción
        data = response.json()
        return JsonResponse(data, safe=False)
    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 404:
            return JsonResponse({"error": f"Hotel {hotel_id} not found"}, status=404)
        return JsonResponse({"error": "Provider HTTP error", "details": str(http_err)}, status=502)
    except requests.exceptions.RequestException as e:
        return JsonResponse({"error": "Cannot reach provider", "details": str(e)}, status=503)