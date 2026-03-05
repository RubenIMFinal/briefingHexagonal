import json
import uuid
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Booking

@csrf_exempt  # evita problemas de CSRF en pruebas locales
def create_booking(request):
    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        data = json.loads(request.body)
        hotel_id = data["hotel_id"]
        room_id = data["room_id"]
        check_in = data["check_in"]
        check_out = data["check_out"]
        guests = data["guests"]

        # Generar booking_id único
        booking_id = str(uuid.uuid4())

        # Guardar en la base de datos
        booking = Booking.objects.create(
            booking_id=booking_id,
            hotel_id=hotel_id,
            room_id=room_id,
            check_in=check_in,
            check_out=check_out,
            guests=guests,
            status="confirmed"
        )

        return JsonResponse({"booking_id": booking.booking_id, "status": booking.status})

    except (KeyError, json.JSONDecodeError):
        return JsonResponse({"error": "Invalid data"}, status=400)

def list_bookings(request):
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    bookings = Booking.objects.all()
    data = []
    for b in bookings:
        data.append({
            "id": b.id,
            "booking_id": b.booking_id,
            "hotel_id": b.hotel_id,
            "room_id": b.room_id,
            "check_in": str(b.check_in),
            "check_out": str(b.check_out),
            "guests": b.guests,
            "status": b.status,
            "created_at": b.created_at.strftime("%Y-%m-%d %H:%M:%S")
        })
    return JsonResponse({"bookings": data})