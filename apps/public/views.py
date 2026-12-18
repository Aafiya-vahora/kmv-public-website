from django.shortcuts import render
from .models import Service


def home(request):
    services = Service.objects.filter(is_featured=True)
    return render(request, 'public/home.html', {'services': services})

def about(request):
    return render(request, 'public/about.html')