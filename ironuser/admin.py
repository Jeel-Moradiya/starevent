

# Register your models here.


from django.contrib import admin, messages
from .models import Booking
from .utils import send_booking_email

# origanaml................ class BookingAdmin(admin.ModelAdmin):
#     list_display = ('name', 'email', 'event', 'number_of_tickets', 'status', 'booked_at')
#     list_filter = ('status', 'event')
#     search_fields = ('name', 'email')

#     def save_model(self, request, obj, form, change):
#         send_email = False
#         if change:
#             old = Booking.objects.get(pk=obj.pk)
#             # Send email if *any* field changed
#             if (
#                 old.status != obj.status or
#                 old.number_of_tickets != obj.number_of_tickets or
#                 old.event != obj.event or
#                 old.name != obj.name or
#                 old.phone != obj.phone or
#                 old.message != obj.message
#             ):
#                 send_email = True

#         super().save_model(request, obj, form, change)

#         if send_email or not change:  # Also send on creation
#             try:
#                 send_booking_email(obj)
#                 messages.success(request, f"✅ Email sent to {obj.email}.")
#             except Exception as e:
#                 messages.error(request, f"❌ Failed to send email: {e}")

# admin.site.register(Booking, BookingAdmin)
from django.contrib import admin, messages
from .models import Booking
from .utils import send_booking_email


class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'event', 'number_of_tickets', 'status', 'booked_at')
    list_filter = ('status', 'event')
    search_fields = ('name', 'email')

    def save_model(self, request, obj, form, change):
        send_email = False

        if change:
            try:
                old = Booking.objects.get(pk=obj.pk)
                # List of fields to track
                tracked_fields = ['status', 'number_of_tickets', 'event', 'name', 'phone', 'message']
                for field in tracked_fields:
                    old_value = getattr(old, field)
                    new_value = getattr(obj, field)
                    if old_value != new_value:
                        send_email = True
                        break
            except Booking.DoesNotExist:
                send_email = True  # fallback, if booking doesn't exist

        else:
            send_email = True  # Send on create

        super().save_model(request, obj, form, change)

        if send_email:
            try:
                send_booking_email(obj)
                messages.success(request, f"✅ Email sent to {obj.email}.")
            except Exception as e:
                messages.error(request, f"❌ Failed to send email: {e}")


admin.site.register(Booking, BookingAdmin)
