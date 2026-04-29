from django.shortcuts import render
from .models import Film, Serial

# Create your views here.

def show_films(request):
    films = Film.objects.all()

    context = {'my_films': films}

    return render(request, 'films.html',context)

def show_serials(request):
    serials = Serial.objects.all()

    context = {'my_serials': serials}

    return render(request, 'serial.html',context)