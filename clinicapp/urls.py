from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('booking/', views.booking, name='booking'),
    path('doctors/', views.doctors_view, name='doctors'), # ഇവിടെ മാറ്റം വരുത്തി
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
]