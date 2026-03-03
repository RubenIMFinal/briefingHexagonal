from rest_framework.decorators import api_view
from rest_framework.response import Response


HOTELS = [
    {
        "id": "hotel_001",
        "name": "Hotel Plaza Mayor",
        "city": "Madrid",
        "description": "Hotel céntrico en el corazón de Madrid",
    },
    {
        "id": "hotel_002",
        "name": "Hotel Costa Azul",
        "city": "Barcelona",
        "description": "Vistas al mar y servicio premium",
    },
]

HOTEL_DETAILS = {
    "hotel_001": {
        "id": "hotel_001",
        "name": "Hotel Plaza Mayor",
        "city": "Madrid",
        "description": "Hotel céntrico en el corazón de Madrid",
        "extended_description": "Nuestro hotel boutique ofrece una experiencia única en pleno centro histórico de Madrid",
        "amenities": ["WiFi gratuito", "Desayuno buffet", "Gimnasio 24h"],
        "rooms": [
            {
                "id": "room_101",
                "number": "101",
                "type": "doble",
                "capacity": 2,
                "price_per_night": 120.00
            },
            {
                "id": "room_102",
                "number": "102",
                "type": "suite",
                "capacity": 4,
                "price_per_night": 250.00
            }
        ]
    },
    "hotel_002": {
        "id": "hotel_002",
        "name": "Hotel Costa Azul",
        "city": "Barcelona",
        "description": "Vistas al mar y servicio premium",
        "extended_description": "Hotel con vistas panorámicas al Mediterráneo y spa exclusivo",
        "amenities": ["Piscina infinita", "Spa", "Restaurante gourmet"],
        "rooms": [
            {
                "id": "room_201",
                "number": "201",
                "type": "doble superior",
                "capacity": 2,
                "price_per_night": 180.00
            }
        ]
    }
}



@api_view(["GET"])
def hotel_list(request):
    return Response({"hotels": HOTELS})

@api_view(["GET"])
def hotel_detail(request, hotel_id):
    hotel = HOTEL_DETAILS.get(hotel_id)

    if not hotel:
        return Response(
            {
                "error": "NOT_FOUND",
                "message": "El hotel solicitado no existe"
            },
            status=404
        )

    return Response(hotel)


import random
import string


@api_view(["POST"])
def create_booking(request):
    data = request.data

    required_fields = ["hotel_id", "room_id", "check_in", "check_out", "guests"]

    for field in required_fields:
        if field not in data:
            return Response(
                {
                    "error": "INVALID_REQUEST",
                    "message": f"Falta el campo {field}"
                },
                status=400
            )

    booking_id = "BK" + "".join(random.choices(string.digits, k=9))

    return Response({
        "booking_id": booking_id,
        "status": "confirmed"
    })


