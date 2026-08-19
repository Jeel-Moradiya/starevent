from django.urls import path
from .views import *
urlpatterns = [

   
    path('delete/<int:id>/',deletecountactusdata,name='deletecountactusdata'),
    path('update/<int:id>/',updatecountactusdata,name='updatecountactusdata'),
    path('addservice/',addservice,name='addservice'),
    path('updateservice/<int:id>/', updateservice, name='updateservice'),
    path('deleteservice/<int:id>/',deleteservice,name='deleteservice'),
    path('updateregister/<int:id>/',updateregister,name='updateregister'),
    path('deleteregister/<int:id>/',deleteregister,name='deleteregister'),
    path('addgallery',addgallery,name='addgallery'),
    path('deletegallery/<int:id>/',deletegallery,name='deletegallery'),
    path('updategallery/<int:id>/',updategallery,name='updategallery'),
    path('addartis/',addartis,name='addartis'),
    path('deleteartis/<int:id>/',deleteartis,name='deleteartis'),
    path('addhomeevent/',addhomeevent,name='addhomeevent'),
    path('addeventimage/',addeventimage,name='addeventimage'),
    path('updateartis/<int:id>/',updateartis,name='updateartis'),
    path('updateevent/<int:id>/',updateevent, name='updateevent'),
    path('deleteevent/<int:id>/',deleteevent, name='deleteevent'),
    path('updatehomeevent/<int:id>/',updatehomeevent,name='updatehomeevent'),
    path('deletehomeevent/<int:id>/',deletehomeevent,name='deletehomeevent'),
    path('updateeventimage/<int:id>/',updateeventimage,name='updateeventimage'),
    path('deleteeventimage/<int:id>/',deleteeventimage,name='deleteeventimage'),
    path('addevent/',addevent,name='addevent'),
    path('updatebooking/<int:id>/',updatebooking,name='updatebooking'),
    path('deletebooking/<int:id>/',deletebooking, name='deletebooking'),

    


]
