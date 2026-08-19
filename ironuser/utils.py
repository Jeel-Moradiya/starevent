
import qrcode
from io import BytesIO
import base64
from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

def generate_qr_code_base64(data):
    qr = qrcode.make(data)
    buffer = BytesIO()
    qr.save(buffer, format='PNG')
    return base64.b64encode(buffer.getvalue()).decode('utf-8')

def send_booking_email(booking):
    # Prepare QR code content
    qr_data = f"""
    Booking ID: {booking.id}
    Name: {booking.name}
    Email: {booking.email}
    Phone: {booking.phone}
    Event: {booking.event.title}
    Date: {booking.event.date}
    Location: {booking.event.location}
    Tickets: {booking.number_of_tickets}
    Message: {booking.message or "-"}
    Status: {booking.status.title()}
    Booked At: {booking.booked_at.strftime('%Y-%m-%d | %H:%M:%S')}
    """

    # Generate QR Code
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color='black', back_color='white')

    # Convert QR to MIMEImage
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    qr_image = MIMEImage(buffer.read())
    qr_image.add_header('Content-ID', '<qr_code>')
    qr_image.add_header('Content-Disposition', 'inline', filename='qrcode.png')

    # Render HTML email body
    html_content = render_to_string('ironuser/ticket_email.html', {
        'booking': booking,
    })

    # Send email
    msg = EmailMultiAlternatives(
        subject=f"🎟 Your Ticket for {booking.event.title}",
        body="This is your event ticket.",
        from_email="jeelmoradiya36@example.com",  # Replace with your actual sender email
        to=[booking.email]
    )
    msg.attach_alternative(html_content, "text/html")
    msg.attach(qr_image)
    msg.send()
