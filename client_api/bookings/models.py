from django.db import models

class Booking(models.Model):

    booking_id = models.CharField(max_length=50)

    hotel_id = models.CharField(max_length=50)
    room_id = models.CharField(max_length=50)

    check_in = models.DateField()
    check_out = models.DateField()

    guests = models.IntegerField()

    status = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.booking_id} - {self.hotel_id}"