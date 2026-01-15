from django.db import models

# Create your models here.
class Departments(models.Model):
    dep_name = models.CharField(max_length=100)
    dep_description = models.TextField()

    def __str__(self):
        return self.dep_name
    
class Doctors(models.Model):
    doc_name = models.CharField(max_length=100)
    doc_specialization = models.CharField(max_length=100)
    doc_department = models.ForeignKey(Departments, on_delete=models.CASCADE)
    doc_image = models.ImageField(upload_to='doctors/')
    def __str__(self):
        return 'Dr. ' + self.doc_name +' - (' + self.doc_specialization + ')'


class booking(models.Model):
    patient_name = models.CharField(max_length=100)
    patient_email = models.EmailField()
    patient_phone = models.CharField(max_length=15)
    doc_name = models.ForeignKey(Doctors, on_delete=models.CASCADE)
    booking_date = models.DateField()
    booked_date = models.DateTimeField(auto_now_add=True)
    
    
    

    def __str__(self):
        return f"Appointment for {self.patient_name} with Dr. {self.doc_name} on {self.booking_date}"
    
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name