from django import forms
from .models import Booking
import datetime

class BookingForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date',
            'min': datetime.date.today().isoformat(),
            'class': 'form-control'
        })
    )
    time = forms.TimeField(
        widget=forms.Select(attrs={'class': 'form-control'}, choices=[
            ('09:00', '9:00 AM'), ('09:30', '9:30 AM'),
            ('10:00', '10:00 AM'), ('10:30', '10:30 AM'),
            ('11:00', '11:00 AM'), ('11:30', '11:30 AM'),
            ('12:00', '12:00 PM'), ('12:30', '12:30 PM'),
            ('13:00', '1:00 PM'), ('13:30', '1:30 PM'),
            ('14:00', '2:00 PM'), ('14:30', '2:30 PM'),
            ('15:00', '3:00 PM'), ('15:30', '3:30 PM'),
            ('16:00', '4:00 PM'), ('16:30', '4:30 PM'),
            ('17:00', '5:00 PM'), ('17:30', '5:30 PM'),
            ('18:00', '6:00 PM'),
        ])
    )

    class Meta:
        model = Booking
        fields = ['client_name', 'client_email', 'client_phone', 'service', 'date', 'time', 'notes']
        widgets = {
            'client_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your full name'}),
            'client_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'your@email.com'}),
            'client_phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+1 (555) 000-0000'}),
            'service': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any special requests or notes...'}),
        }
