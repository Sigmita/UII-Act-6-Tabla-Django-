# suscripciones_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # Aquí irían otras URLs para crear, editar, eliminar, si las implementas más adelante
]