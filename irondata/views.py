from django.shortcuts import render

from django.shortcuts import redirect
from irondecine.contactusforms import*
from django.http import HttpResponse
from .models import *
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from .forms import *  
from django.contrib import messages
from django.contrib.auth.models import User
from ironuser.models import *
from ironuser.utils import send_booking_email 

# Create your views here.


# def countactusdatashow(request):
#     query = request.GET.get('search')
#     if query:
#         coundata=Countactus.objects.filter( Q(name__icontains=query) |
#             Q(phoneno__icontains=query) |
#             Q(email__icontains=query) |
#             Q(massage__icontains=query))
#     else:
#         coundata = Countactus.objects.all()
#     countactusdatass={
#         'countactusdatas':coundata,
#         'search_term': query
#     }
     
#     return  render(request,'irondata\countactusdata.html',countactusdatass)




@login_required(login_url='/adminlogin/')
def deletecountactusdata(request,id):
    i=Countactus.objects.get(id=id)
    i.delete()
    messages.success(request, " delete successfully!")
    return redirect('/countactusdata/')

# @login_required(login_url='/adminlogin/')
# def updatecountactusdata(request,id):
#     up=Countactus.objects.get(id=id)
#     print(up)
#     if request.method == 'POST':
#         contactname=request.POST.get('name')
#         contactphoneno=request.POST.get('phoneno')
#         contactemail=request.POST.get('email')
#         contactmessage=request.POST.get('massage')
#         up.name=contactname
#         up.phoneno=contactphoneno
#         up.email=contactemail
#         up.massage=contactmessage

#         up.save()
#         messages.success(request, "Updated successfully!")
#         return redirect('/countactusdata/')
    
#     updatedata={
#         'updateddata':up
#     }
#     return render(request, 'irondata/updateforcontactus.html',updatedata)


@login_required(login_url='/adminlogin/')
def updatecountactusdata(request, id):
    up = Countactus.objects.get(id=id)

    if request.method == 'POST':
        contactname = request.POST.get('name')
        contactphoneno = request.POST.get('phoneno')
        contactemail = request.POST.get('email')
        contactmessage = request.POST.get('massage')

        if contactname and contactphoneno and contactemail and contactmessage:
            up.name = contactname
            up.phoneno = contactphoneno
            up.email = contactemail
            up.massage = contactmessage
            up.save()
            messages.success(request, "Updated successfully!")
            return redirect('/countactusdata/')
        else:
            messages.error(request, "Update failed! All fields are required.")

    return render(request, 'irondata/updateforcontactus.html', {'updateddata': up})


def addservice(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Service added successfully.')
            return redirect('adminservice')  # Or wherever you list services
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        form = ServiceForm()

    return render(request, 'irondata/addservice.html', {'form': form})


@login_required(login_url='/adminlogin/')
def updateservice(request, id):
    service = Service.objects.get(id=id)


    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')  # Optional image upload

        service.title = title
        service.description = description

        if image:
            service.image = image

        service.save()
        messages.success(request, "Service updated successfully!")
        return redirect('/adminservice/')

    context = {
        'updateddata': service
    }
    return render(request, 'irondata/updateservice.html', context)


@login_required(login_url='/adminlogin/')
def deleteservice(request,id):
    i=Service.objects.get(id=id)
    i.delete()
    messages.success(request, "Service delete successfully!")
    return redirect('/adminservice/')

@login_required(login_url='/adminlogin/')
def updateregister(request,id):
    user = User.objects.get(id=id)

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        user.username = username
        user.email = email
        user.is_staff = True

        if password1 or password2:
            if password1 != password2:
                messages.error(request, "Passwords do not match.")
                return render(request, 'irondata/updateregister.html', {'user': user})
            else:
                user.set_password(password1)

        user.save()
        messages.success(request, "User updated successfully!")
        return redirect('/userregisterdata/')  # adjust to your URL
    return render(request, 'irondata/updateregister.html', {'user': user})



@login_required(login_url='/adminlogin/')
def deleteregister(request,id):
    i=User.objects.get(id=id)
    i.delete()
    messages.success(request, " delete successfully!")
    return redirect('/userregisterdata/')


def addgallery(request):
    if request.method == 'POST':
        form = GalleryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Gallery added successfully.')
            return redirect('admingallery')  # Or wherever you list services
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        form = GalleryForm()

    return render(request, 'irondata/addgallery.html', {'form': form})


@login_required(login_url='/adminlogin/')
def updategallery(request, id):
    gallery = Gallery.objects.get(id=id)


    if request.method == 'POST':
        title = request.POST.get('title')
        
        image = request.FILES.get('image')  # Optional image upload

        gallery.title = title
        

        if image:
            gallery.image = image

        gallery.save()
        messages.success(request, "Gallery updated successfully!")
        return redirect('/admingallery/')

    context = {
        'updateddata': gallery
    }
    return render(request, 'irondata/updategallery.html', context)




@login_required(login_url='/adminlogin/')
def deletegallery(request,id):
    i=Gallery.objects.get(id=id)
    i.delete()
    messages.success(request, " delete successfully!")
    return redirect('/admingallery/')

@login_required(login_url='/adminlogin/')
def addartis(request):
    if request.method == 'POST':
        form = HomeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artis added successfully.')
            return redirect('adminartis')  # Or wherever you list services
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        form = HomeForm()

    return render(request, 'irondata/addartis.html', {'form': form})



@login_required(login_url='/adminlogin/')
def updateartis(request, id):
     artis = Home.objects.get(id=id)
     if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')  # Optional image upload

        artis.title = title
        artis.description = description

        if image:
            artis.image = image

        artis.save()
        messages.success(request, "Artis updated successfully!")
        return redirect('/adminartis/')
     
     
     context = {
        'updateddata': artis
        }
     return render(request, 'irondata/updateartis.html', context)


@login_required(login_url='/adminlogin/')
def deleteartis(request,id):
    i=Home.objects.get(id=id)
    i.delete()
    messages.success(request, " delete successfully!")
    return redirect('/adminartis/')





@login_required(login_url='/adminlogin/')
def addhomeevent(request):
    if request.method == 'POST':
        form = EventaddForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event added successfully.')
            return redirect('adminhomeevent')  # Or wherever you list services
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        form = EventaddForm()

    return render(request, 'irondata/addhomeevent.html', {'form': form})



@login_required(login_url='/adminlogin/')
def updatehomeevent(request, id):
     event = Eventadd.objects.get(id=id)
     if request.method == 'POST':
        title = request.POST.get('title')
        location = request.POST.get('location') 
        description = request.POST.get('description')
        image = request.FILES.get('image')  # Optional image upload

        event.title = title
        event.location = location
        event.description = description

        if image:
            event.image = image

        event.save()
        messages.success(request, "Event updated successfully!")
        return redirect('/adminhomeevent/')
     
     
     context = {
        'updatedata': event
        }
     return render(request, 'irondata/updatehomeevent.html', context)



@login_required(login_url='/adminlogin/')
def deletehomeevent(request,id):
    i=Eventadd.objects.get(id=id)
    i.delete()
    messages.success(request, " delete successfully!")
    return redirect('/adminhomeevent/')





@login_required(login_url='/adminlogin/')
def addeventimage(request):
    if request.method == 'POST':
        form = EventimageaddForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'EventImage added successfully.')
            return redirect('admineventimage')  # Or wherever you list services
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        form = EventimageaddForm()

    return render(request, 'irondata/addeventimage.html', {'form': form})



@login_required(login_url='/adminlogin/')
def updateeventimage(request, id):
     event = Eventimage.objects.get(id=id)
     if request.method == 'POST':
        
        image = request.FILES.get('image')  # Optional image upload

       

        if image:
            event.image = image

        event.save()
        messages.success(request, "EventImage updated successfully!")
        return redirect('/admineventimage/')
     
     
     context = {
        'updateddata': event
        }
     return render(request, 'irondata/updateeventimage.html', context)



@login_required(login_url='/adminlogin/')
def deleteeventimage(request,id):
    i=Eventimage.objects.get(id=id)
    i.delete()
    messages.success(request, " delete successfully!")
    return redirect('/admineventimage/')





@login_required(login_url='/adminlogin/')
def addevent(request):
    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Event added successfully.')
            return redirect('adminevent')  # Or wherever you list services
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        form = EventForm()

    return render(request, 'irondata/addevent.html', {'form': form})


def updateevent(request, id):
    event =Event.objects.get(id=id)

    if request.method == 'POST':
        event.title = request.POST.get('title')
        event.location = request.POST.get('location')
        event.category = request.POST.get('category')
        event.date = request.POST.get('date')
        event.start_time = request.POST.get('start_time')
        event.end_time = request.POST.get('end_time')
        event.status = request.POST.get('status')
        event.capacity = request.POST.get('capacity')
        event.contact_email = request.POST.get('contact_email')
        event.is_featured = bool(request.POST.get('is_featured'))
        event.description = request.POST.get('description')
        event.price = request.POST.get('price') or 0
        image = request.FILES.get('image')
        if image:
            event.image = image

        event.save()
        messages.success(request, "Event updated successfully!")
        return redirect('/adminevent/')  # update to your actual redirect view

    context = {
        'event': event
    }
    return render(request, 'irondata/updateevent.html', context)



def deleteevent(request, id):
    event =Event.objects.get(id=id)
    event.delete()
    messages.success(request, "Event deleted successfully!")
    return redirect('/adminevent/') 




def updatebooking(request, id):
    booking =Booking.objects.get(id=id)
    if request.method == 'POST':

        old_booking = Booking.objects.get(id=id)

        booking.name = request.POST.get('name')
        booking.email = request.POST.get('email')
        booking.phone = request.POST.get('phone')
        booking.number_of_tickets = request.POST.get('number_of_tickets')
        booking.message = request.POST.get('message')
        booking.status = request.POST.get('status')

        event_id = request.POST.get('event')
        if event_id:
            booking.event = Event.objects.get(id=event_id)

        fields_to_check = ['name', 'email', 'phone', 'number_of_tickets', 'message', 'status', 'event']
        send_mail = any(
            str(getattr(old_booking, field)) != str(getattr(booking, field))
            for field in fields_to_check
        )

        booking.save()

        if send_mail:
            try:
                send_booking_email(booking)
                messages.success(request, f"Booking updated and email sent to {booking.email}.")
            except Exception as e:
                messages.error(request, f"Booking updated but email failed: {e}")
        else:
            messages.success(request, "Booking updated successfully (no changes to send email).")

        return redirect('/adminbooking/')


    context = {
        'booking': booking,
        'events': Event.objects.all()
    }
    return render(request, 'irondata/updatebooking.html', context)



def deletebooking(request, id):
    booking =Booking.objects.get (id=id)
    booking.delete()
    messages.success(request, "Booking deleted successfully!")
    return redirect('/adminbooking/')



