from django.urls import path
from .views import create_booking, list_bookings

urlpatterns = [
    path("bookings", create_booking),
    path("bookings/list", list_bookings),
]