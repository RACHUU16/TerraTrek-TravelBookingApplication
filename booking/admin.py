from django.contrib import admin
from .models import Trip, Ticket, Customer

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('title', 'destination', 'start_date', 'end_date', 'price', 'max_participants')
    list_filter = ('destination', 'start_date', 'end_date')
    search_fields = ('title', 'description', 'destination')
    date_hierarchy = 'start_date'
    ordering = ('-start_date',)
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'destination', 'image')
        }),
        ('Dates and Pricing', {
            'fields': ('start_date', 'end_date', 'price', 'max_participants')
        }),
    )

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('trip', 'customer', 'number_of_tickets', 'total_price', 'booking_date')
    list_filter = ('trip', 'booking_date')
    search_fields = ('trip__title', 'customer__user__username')
    date_hierarchy = 'booking_date'
    ordering = ('-booking_date',)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone_number', 'address')
    search_fields = ('user__username', 'user__email', 'phone_number')
