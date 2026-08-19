from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from ironuser.forms import*
from irondata.forms import*
from irondata.models import *  
from ironuser.models import *  



from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from email.mime.image import MIMEImage
# from ironuser.utils import generate_qr_code_base64

import qrcode
import base64
from io import BytesIO




# def userregister(request):
#     if request.method=='POST':
#         uname=request.POST.get('username')
#         email=request.POST.get('email')
#         password1=request.POST.get('password1')
#         password2=request.POST.get('password2')
#         if User/object.filter(username=uname).exists():
#             messages.info(request,'user already taken')
#             return render(request,'ironuser/userregister.html')
#         u=User.objects.create(username=uname,email=email)
#         u.set_password(password1)
#         u.save()
#         return HttpResponsett('user created')
        
#     return render(request,'ironuser/userregister.html')

def userregister(request):
   

    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'ironuser/userregister.html')

        if User.objects.filter(username=uname).exists():
            messages.info(request, 'Username already taken.')
            return render(request, 'ironuser/userregister.html')

        user = User.objects.create_user(username=uname, email=email, password=password1)
        user.save()
        messages.success(request, 'User created successfully.')
        return render(request,'ironuser/userlogin.html')
    return render(request, 'ironuser/userregister.html')
def userlogin(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        password1 = request.POST.get('password1')
        if not User.objects.filter(username=uname).exists():
            messages.info(request,'username is unvalid')
            return render(request,'ironuser/userlogin.html')
        else:
            u = authenticate(username=uname,password=password1)
            if u is not None:
                login(request,u)
                return redirect('home')
                # return render(request,'irondecine/home.html')
            else:
                messages.info(request,'unvalied password')
                return render(request,'ironuser/userlogin.html')
        
    
    return render(request,'ironuser/userlogin.html')


# def userregisterdata(request):
#     r1 = User.objects.all()
#     paginator = Paginator(r1, 2)  # 5 users per page
#     page_number = request.GET.get('page')
#     jeel= paginator.get_page(page_number)
#     print(jeel)
#     print(paginator)
#     print(page_number)
    
#     context={
#         'jeell':jeel
#     }
#     return render(request,'ironuser/userregisterdata.html',context)






# def updateuserregister(request,id):
#     up=User.objects.get(id=id)
#     print(up)
#     if request.method == 'POST':
#         uname=request.POST.get('username')
#         uemail=request.POST.get('email')
#         upassword=request.POST.get('password1')
#         up.username=uname
#         up.email=uemail
#         up.password1=upassword

#         up.save()
#         return redirect('/userregisterdata/')
    
#     updatedata={
#         'updateddata':up
#     }
#     return render(request, 'ironuser/updateuserregister.html.html',updatedata)
@login_required(login_url='/adminlogin/')
def updateuserregister(request, id):
    user = User.objects.get(id=id)

    if request.method == 'POST':
        uname = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password1')

        user.username = uname
        user.email = email

        if password:
            user.set_password(password)  # Important: Never store raw passwords
        user.save()

        messages.success(request, 'User updated successfully!')
        return redirect('/userregisterdata/')  # Redirect to user data list

    return render(request, 'ironuser/updateuserregister.html', {'updateddata': user})


def userlogout(request):
    logout(request)
    return redirect('home')





@login_required(login_url='/userlogin/')
def book_event(request, id):
    event = Event.objects.get(id=id)
    # payment_info = {
    #         'qr_image': '/static/assets/images/qrcode.jpg',  # put your QR code image here
    #         'upi_id': 'jeelmoradiya@sbi'
    #     }
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.event = event
            booking.user = request.user
            booking.payment_status = 'paid'  
            # frjfkfj
            ticket_count = booking.number_of_tickets

            # ✅ 1. Limit: Max 5 tickets per user per event
            user_total = Booking.objects.filter(
                user=request.user, event=event
            ).aggregate(total=Sum('number_of_tickets'))['total'] or 0

            if user_total + ticket_count >5:
                messages.error(request, f"⚠️❌ You can only book up to 5 tickets per event. You already booked.")
                return redirect('event')

            # ✅ 2. Limit: Cannot exceed event capacity
            tickets_booked = Booking.objects.filter(event=event).aggregate(total=Sum('number_of_tickets'))['total'] or 0
            tickets_left = event.capacity - tickets_booked

            if ticket_count > tickets_left:
                messages.error(request, f"⚠️ Only {tickets_left} tickets left for this event.")
                return redirect('event')
            
            # jedde
            booking.save()
            # Here you could integrate actual payment gateway
            # After successful payment, update:
            # booking.payment_status = 'paid'
            # booking.save()

            # Send ticket email
            total_price = event.price * booking.number_of_tickets
            send_booking_email(request.user, booking)

            messages.success(request, "🎉 ✅ Booking successful! Ticket sent to your email.")
            return redirect('event')
    else:
        form = BookingForm()
    return render(request, 'ironuser/bookevent.html', {'form': form, 'event': event, })#'payment_info': payment_info






def send_booking_email(user, booking):
    total_price = booking.number_of_tickets * booking.event.price
    # qr_data = f"""
    # Booking ID: {booking.id}
    # Event: {booking.event.title}
    # Date: {booking.event.date}
    # Location: {booking.event.location}
    # Tickets: {booking.number_of_tickets}
    # """
    qr_data = f"""
    Booking ID: {booking.id}
    Name: {booking.name}
    Email: {booking.email}
    Phone: {booking.phone}
    Event: {booking.event.title}
    Date: {booking.event.date}
    Location: {booking.event.location}
    Tickets: {booking.number_of_tickets}
    Total Price: {total_price}
    Message: {booking.message or "-"}
    Status: {booking.status.title()}
    Booked At: {booking.booked_at.strftime('%Y-%m-%d | %H:%M:%S')}
    """

    # Generate QR Code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color='black', back_color='white')

  
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    # qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
    qr_image = MIMEImage(buffer.read())
    qr_image.add_header('Content-ID', '<qr_code>')
    qr_image.add_header('Content-Disposition', 'inline', filename='qrcode.png')




    html_content = render_to_string('ironuser/ticket_email.html', {
        'user': user,
        'booking': booking,
        'total_price': total_price,
        
    })
 
    # Send email
    msg = EmailMultiAlternatives(
        subject=f"🎟 Your Ticket for {booking.event.title}",
        body="This is your event ticket.",
        from_email="jeelmoradiya36@example.com",  # ✅ Replace this with your real sender email
        to=[booking.email]
    )
    msg.attach_alternative(html_content, "text/html")
    msg.attach(qr_image)

    msg.send()