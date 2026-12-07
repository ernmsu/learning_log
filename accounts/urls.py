"""Defies URL patterns for accounts"""

from django.urls import path, include
from . import views

app_name = 'accounts'

urlpatterns = [
    #include default authentication URLs
    path('', include('django.contrib.auth.urls')),
    #registration page
    path('register/', views.register, name='register'),
]