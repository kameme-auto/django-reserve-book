from django import forms

from .models import Reservation


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['customer_name', 'phone', 'email', 'date', 'time', 'party_size', 'status', 'memo']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'party_size': forms.NumberInput(attrs={'min': 1}),
        }
