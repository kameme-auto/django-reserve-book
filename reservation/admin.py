from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['date', 'time', 'customer_name', 'party_size', 'status']
    list_filter = ['status', 'date']
    search_fields = ['customer_name', 'phone']
