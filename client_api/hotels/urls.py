from django.urls import path
from . import views

urlpatterns = [
    path('hotels', views.get_hotels),                    # Lista todos los hoteles
    path('hotels/<str:hotel_id>', views.get_hotel_detail),  # Detalle de hotel
]