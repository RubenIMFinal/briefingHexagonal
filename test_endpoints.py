import requests

base = "http://localhost:8002"

# Crear reserva
res = requests.post(f"{base}/bookings", json={
    "hotel_id": "hotel_001",
    "room_id": "room_102",
    "check_in": "2026-03-15",
    "check_out": "2026-03-18",
    "guests": 2
})
print("POST /bookings", res.status_code, res.json())

# Listar reservas
res_list = requests.get(f"{base}/bookings/list")
print("GET /bookings/list", res_list.status_code, res_list.json())

# Listar hoteles
res_hotels = requests.get(f"http://localhost:8002/hotels")
print("GET /hotels", res_hotels.status_code, res_hotels.json())