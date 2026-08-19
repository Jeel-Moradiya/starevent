from django.db.models import *
from django.db import models
from django.contrib.auth.models import User
from irondata.models import*
# Create your models here.
# class Booking(models.Model):
#     STATUS_CHOICES = [
#         ('pending', 'Pending'),
#         ('confirmed', 'Confirmed'),
#         ('cancelled', 'Cancelled'),
#     ]

#     event = models.ForeignKey(Event, on_delete=models.CASCADE)
#     name = models.CharField(max_length=100)
#     email = models.EmailField()
   
#     phone = models.CharField(max_length=15, default='0000000000')

#     number_of_tickets = models.PositiveIntegerField(default=1)
#     message = models.TextField(blank=True, null=True)
#     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
#     booked_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"{self.name} ({self.number_of_tickets}) - {self.event.title}"




from django.contrib.auth.models import User

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending','Pending'),
        ('confirmed','Confirmed'),
        ('cancelled','Cancelled')
    ]

    PAYMENT_METHOD_CHOICES = [
        ('qr','QR Code'),
        ('upi','UPI'),
        ('card','Card'),
        
    ]

    PAYMENT_STATUS_CHOICES = [
        ('pending','Pending'),
        ('paid','Paid'),
        ('failed','Failed')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, default='0000000000')
    number_of_tickets = models.PositiveIntegerField(default=1)
    message = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Conform')

    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES, default='qr')
    payment_status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default='pending')

    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.number_of_tickets}) - {self.event.title} - {self.payment_status}"
    # user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True) 
    # event = models.ForeignKey(Event, on_delete=models.CASCADE)
    # name = models.CharField(max_length=100)
    # email = models.EmailField()
    # phone = models.CharField(max_length=15, default='0000000000')
    # number_of_tickets = models.PositiveIntegerField(default=1)
    # message = models.TextField(blank=True, null=True)
    # status = models.CharField(
    #     max_length=10,
    #     choices=[('pending', 'Pending'), ('confirmed', 'Confirmed'), ('cancelled', 'Cancelled')],
    #     default='pending'
    # )
    #     # NEW FIELDS FOR PAYMENT
    # payment_method = models.CharField(
    #     max_length=20,
    #     choices=[
    #         ('qr', 'QR Code'),
    #         ('upi', 'UPI'),
    #         ('card', 'Card'),
    #         ('cash', 'Cash')
    #     ],
    #     default='qr'
    # )
    # payment_status = models.CharField(
    #     max_length=10,
    #     choices=[('pending', 'Pending'), ('paid', 'Paid'), ('failed', 'Failed')],
    #     default='pending'
    # )
    # booked_at = models.DateTimeField(auto_now_add=True)

    # def __str__(self):
    #     return f"{self.name} ({self.number_of_tickets}) - {self.event.title}"
