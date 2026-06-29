from django.db import models

class Appointment(models.Model):
    SERVICES = [
        ('cleaning', 'Teeth Cleaning'),
        ('whitening', 'Teeth Whitening'),
        ('checkup', 'Routine Checkup'),
        ('implant', 'Dental Implants'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    service = models.CharField(max_length=50, choices=SERVICES)
    doctor = models.CharField(max_length=100, blank=True, null=True) 
    date = models.DateField()
    time = models.TimeField()
    message = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.service} on {self.date}"

class Consultation(models.Model):
    DEPARTMENT_CHOICES = [
        ('general', 'General Dentistry'),
        ('ortho', 'Orthodontics'),
        ('pediatric', 'Pediatric Dentistry'),
        ('periodontics', 'Periodontics'),
    ]

    DOCTOR_CHOICES = [
        ('dr_smith', 'Dr. John Smith (General)'),
        ('dr_doe', 'Dr. Jane Doe (Orthodontics)'),
        ('dr_allen', 'Dr. Barry Allen (Pediatric)'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, null=True, blank=True)
    place = models.CharField(max_length=100)
    age = models.IntegerField()
    phone_number = models.CharField(max_length=15)
    consultation_date = models.DateField()
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    doctor = models.CharField(max_length=50, choices=DOCTOR_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Consultation for {self.name} on {self.consultation_date}"

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialty = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    experience = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"
    