from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Event, Reservation


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'venue',
        'date',
        'status',
        'available_seats',
        'total_seats'
    )

    list_filter = (
        'status',
        'venue',
        'date'
    )

    search_fields = (
        'title',
        'venue'
    )


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'event',
        'attendee_name',
        'attendee_email',
        'seats_reserved',
        'status',
        'created_at'
    )

    list_filter = (
        'status',
        'event'
    )

    search_fields = (
        'attendee_name',
        'attendee_email'
    )