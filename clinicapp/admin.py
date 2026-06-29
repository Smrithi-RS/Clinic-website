from django.contrib import admin
from .models import Appointment, ContactMessage, Consultation, Doctor

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'service', 'date', 'phone')
    list_filter = ('date', 'service')
    search_fields = ('name', 'phone', 'email')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'message')

@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('name', 'place', 'age', 'consultation_date', 'department', 'doctor')
    list_filter = ('consultation_date', 'department', 'doctor')
    search_fields = ('name', 'place', 'phone_number')

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty', 'qualification', 'experience')
    list_filter = ('specialty',)
    search_fields = ('name', 'specialty')