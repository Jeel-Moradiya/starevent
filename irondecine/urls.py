from django.urls import path
from .views import *
urlpatterns = [
    path('',indexpage, name='home'),  # home = "/"
    
    path('about/',aboutpage, name='about'),
    path('gallery/',gallerypage, name='gallery'),
    path('service/', servicepage, name='service'),
    path('contactus/',contactuspage, name='contactus'), 
    path('error/', errorpage, name='error'), 
    path('countactuscsv/',countactuscsv),
    path('countactusexcel/',countactusexcel),
    path('event/',eventpage,name='event'),
    # path('countactusdata/', countactusdatashow, name='countactusdata'), #contactus na data aanathi pan joy shakay and contactus page par pan joy shakay
    path('mybookings/',mybookings, name='mybookings'),

]
