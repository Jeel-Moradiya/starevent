"""
URL configuration for ironplus project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('irondecine.urls')),
    path('',include('admindashbord.urls')),
    path('',include('irondata.urls')),
    path('', include('ironuser.urls')),
    
    
    
    # path('',irondecinepage.indexpage, name='home'),
    # path('about/',irondecinepage.aboutpage,name='about'),
    # path('gallery/',irondecinepage.gallerypage,name='gallery'),
    # path('service/',irondecinepage.servicepage,name='service'),
    # path('contactus/',irondecinepage.contactuspage,name='countactus'),




#     path('', irondecinepage.indexpage, name='home'),  # home = "/"
    
#     path('about/', irondecinepage.aboutpage, name='about'),
#     path('gallery/', irondecinepage.gallerypage, name='gallery'),
#     path('service/', irondecinepage.servicepage, name='service'),
#     path('contactus/', irondecinepage.contactuspage, name='contactus'), 
#     path('error/', irondecinepage.errorpage, name='error'), 
#     path('countactusdata/', irondecinepage.countactusdatashow, name='countactusdata'), 
#     path('delete/<int:id>/',irondecinepage.deletecountactusdata),
#     path('update/<int:id>/',irondecinepage.updatecountactusdata),
#
 ]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
