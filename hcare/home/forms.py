from django import forms
from .models import booking
class BookingForm(forms.ModelForm):
    class Meta:
        model = booking
        fields = [
            'patient_name',
            'patient_email',
            'patient_phone',
            'doc_name',
            'booking_date',
        ]

        widgets = {
            'booking_date': forms.DateInput(attrs={'type': 'date'}),
        }
