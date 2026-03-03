from django.urls import path
from . import views

urlpatterns = [
    path("hotels", views.hotel_list), #para la lista de hoteles.
    path("hotels/<str:hotel_id>", views.hotel_detail), #ruta para hotel específico.
    path("bookings", views.create_booking), #ruta para reservas.
]
