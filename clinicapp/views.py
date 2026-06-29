from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Appointment, ContactMessage, Consultation, Doctor

# ഡോക്ടർമാരുടെ ലിസ്റ്റ് (ഹാർഡ്കോഡ് ചെയ്തത് - ആവശ്യമില്ലെങ്കിൽ ഇത് നീക്കം ചെയ്യാം)
def get_doctors_list():
    return [
        {'name': 'Dr. Sarah Jenkins', 'specialty': 'General Dentistry', 'qualification': 'BDS', 'experience': '6'},
        {'name': 'Dr. Ryan El-Amin', 'specialty': 'Cosmetic Whitening', 'qualification': 'MDS', 'experience': '8'},
        {'name': 'Dr. John Smith', 'specialty': 'Implantologist', 'qualification': 'DDS', 'experience': '14'},
        {'name': 'Dr. Marcus Vance', 'specialty': 'Endodontist', 'qualification': 'MDS', 'experience': '10'},
        {'name': 'Dr. Jane Doe', 'specialty': 'Orthodontist', 'qualification': 'MDS', 'experience': '12'},
        {'name': 'Dr. Barry Allen', 'specialty': 'Pediatric Dentist', 'qualification': 'BDS', 'experience': '7'},
    ]

def home(request):
    return render(request, 'home.html', {'doctors': get_doctors_list()})

# ഡോക്ടേഴ്സ് പേജിനായി ഡാറ്റാബേസ് ഉപയോഗിക്കുന്ന ഫങ്ഷൻ
def doctors_view(request):
    # ഡാറ്റാബേസിൽ നിന്ന് എടുക്കുന്നു
    doctors = Doctor.objects.all() 
    
    return render(request, 'doctors.html', {
        'doctors': doctors,
        'hide_navbar': True,  # ഇതാണ് നാവിഗേഷൻ ബാർ ഹൈഡ് ചെയ്യാൻ സഹായിക്കുന്നത്
    })

def booking(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        place = request.POST.get('place')
        age = request.POST.get('age')
        phone = request.POST.get('phone')
        date = request.POST.get('date')
        department = request.POST.get('department')
        doctor = request.POST.get('doctor')

        Consultation.objects.create(
            name=name, email=email, place=place, age=age, 
            phone_number=phone, consultation_date=date, 
            department=department, doctor=doctor
        )
        
        messages.success(request, f"Thank you {name}, your appointment request has been submitted successfully!")
        return redirect('/') 
        
    return render(request, 'booking.html')

def services(request):
    return render(request, 'services.html')

def contact(request):
    if request.method == 'POST':
        c_name = request.POST.get('name')
        c_email = request.POST.get('email')
        c_message = request.POST.get('message')
        ContactMessage.objects.create(name=c_name, email=c_email, message=c_message)
        
        messages.success(request, f"Thank you, {c_name}! Your message has been sent successfully.")
        return redirect('/#contact')
        
    return render(request, 'contact.html')