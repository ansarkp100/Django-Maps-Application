# maps/views.py
from .models import Location
from django.shortcuts import render

def map_view(request):
    return render(request, 'map.html')

