from django.db import models
from django.contrib.auth.models import User
from django.db.models import Sum
# Create your models here.


class Service(models.Model):
    
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='service_images/', null=True, blank=True)

    def __str__(self):
        return self.title




class Gallery(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='gallery/')
    

    def __str__(self):
        return self.title

class Home(models.Model):
    title = models.CharField(max_length=100, help_text="enter a artis name")
    description = models.TextField(blank=True, null=True, help_text="description of artis")
    image = models.ImageField(upload_to='home_images/')
    

    def __str__(self):
        return self.title
    

class Eventadd(models.Model):
    title = models.CharField(max_length=100, help_text="name of event")
    location = models.CharField(max_length=100, help_text="location of event")
    description = models.TextField(blank=True, null=True, help_text=" description of event")
    image = models.ImageField(upload_to='home_images/')
    

    def __str__(self):
        return self.title
    


class Eventimage(models.Model):
    image = models.ImageField(upload_to='event_images/', help_text="Upload event image")

    def __str__(self):
        return f"Event Image {self.id}"






class Event(models.Model):
    CATEGORY_CHOICES = [
        ('conference', 'Conference'),
        ('workshop', 'Workshop'),
        ('concert', 'Concert'),
        ('webinar', 'Webinar'),
        ('festival', 'Festival'),
        ('seminar', 'Seminar'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=100, help_text="Name of the event")
    location = models.CharField(max_length=150, help_text="Location of the event")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    description = models.TextField(help_text="Detailed description of the event")
    date = models.DateField(help_text="Date of the event")
    start_time = models.TimeField(help_text="Start time")
    end_time = models.TimeField(help_text="End time")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    image = models.ImageField(upload_to='event_images/', blank=True, null=True, help_text="Main event image")
    capacity = models.PositiveIntegerField(default=100, help_text="Max number of attendees")
    contact_email = models.EmailField(help_text="Organizer contact email")
    is_featured = models.BooleanField(default=False, help_text="Mark as main event")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title}  ({self.date}) - ₹{self.price}"
    # ✅ Helper: total booked tickets
    def tickets_booked(self):
        from ironuser.models import Booking  # adjust path if Booking is in another app
        return Booking.objects.filter(event=self).aggregate(total=Sum('number_of_tickets'))['total'] or 0

    # ✅ Helper: tickets still available
    def tickets_available(self):
        return self.capacity - self.tickets_booked()