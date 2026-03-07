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

    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get('date')
        time = cleaned_data.get('time')
        status = cleaned_data.get('status')

        if date and time:
            qs = Reservation.objects.filter(
                date=date,
                time=time,
                status=Reservation.STATUS_CONFIRMED,
            )
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError(
                    'この日時には既に予約があります。別の日時を選択してください。'
                )
        return cleaned_data
