from multiprocessing import context
from django.shortcuts import render
from django.http import HttpResponse
from .models import ContactMessage, Departments, Doctors
from .forms import BookingForm

# Create your views here.
def index(request):

    numbers={
         'num1':[1,2,3,4,5,6,7,8,9,10]
    }
   
    return render(request, 'index.html',numbers)

def about(request):
     return render(request, 'about.html')


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'booking_success.html')
    form = BookingForm()
    context = {
        'form': form
    }
    return render(request, 'booking.html', context)


def doctors(request):
    dict_doctors = {
        'doctors': Doctors.objects.all()
    }
    return render(request, 'doctors.html', dict_doctors)


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return render(request, "contact.html", {
            "success": True
        })

    return render(request, "contact.html")

def department(request):
     dict_departments = {
         'departments': Departments.objects.all()
     }

     return render(request, 'department.html', dict_departments)   