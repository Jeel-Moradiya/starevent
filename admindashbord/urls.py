from django.urls import path
from .views import *
urlpatterns = [
    path('admindashbord/', admindashbord, name='admindashbord'),
    path('adminregister/',adminregister, name='adminregister'),
    path('adminlogin/',adminlogin, name='adminlogin'),
    path('adminlogout/',adminlogout, name='adminlogout'),
    path('countactusdata/', countactusdatashow, name='countactusdata'),
    path('adminservice/',adminservice, name='adminservice'),
    path('userregisterdata/', userregisterdata, name='userregisterdata'),
    path('registercsv/',registercsv,name='registercsv'),
    path('registerexcel/',registerexcel,name='registerexcel'),
    path('admingallery/',admingallery,name='admingallery'),
    path('adminartis/',adminartis,name='adminartis'),
    path('adminhomeevent/',adminhomeevent,name='adminhomeevent'),
    path('admineventimage/',admineventimage,name='admineventimage'),
    path('adminevent/',adminevent,name='adminevent'),
    path('adminbooking/',adminbooking,name='adminbooking'),
    path('downloadbookings/',download_booking_excel, name='download_booking_excel'),
     path('downloadbookingcsv/',download_booking_csv, name='download_booking_csv'),



]
