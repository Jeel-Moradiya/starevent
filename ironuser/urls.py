from django.urls import path
from .views import *
urlpatterns = [
    path('userregister/',userregister, name='userregister'),
    path('userlogin/',userlogin, name='userlogin'),
    # path('userregisterdata/', userregisterdata, name='userregisterdata'),
    path('updateuserregister/<int:id>/',updateuserregister),
    path('userlogout',userlogout,name='userlogout'),
    path('register/<int:id>/', book_event, name='book_event'),


]
