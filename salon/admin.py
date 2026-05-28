from django.contrib import admin
from .models import Service, Booking, Testimonial


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'service', 'date', 'time', 'status', 'client_phone', 'created_at')
    list_filter = ('status', 'service', 'date')
    search_fields = ('client_name', 'client_email', 'client_phone')
    list_editable = ('status',)
    ordering = ('-date', '-time')
    date_hierarchy = 'date'


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'duration', 'is_featured')
    list_filter = ('category', 'is_featured')
    list_editable = ('is_featured',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'service', 'rating')


admin.site.site_header = "GlowUp Salon Admin"
admin.site.site_title = "GlowUp Salon"
admin.site.index_title = "Salon Management"
