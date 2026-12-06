# maps/urls.py
from django.urls import path, include
from .views import map_view

urlpatterns = [
    path('', map_view, name='map'),
]
