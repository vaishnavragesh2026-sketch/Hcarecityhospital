from django.contrib import admin
from .models import ContactMessage, Departments,Doctors, booking
# Register your models here.
admin.site.register(Departments)
admin.site.register(Doctors)


class BookingAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'doc_name', 'booking_date', 'booked_date')
    search_fields = ('patient_name', 'doc_name__doc_name')
    list_filter = ('booking_date',)
admin.site.register(booking, BookingAdmin)

admin.site.register(ContactMessage)