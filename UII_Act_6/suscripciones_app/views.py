# suscripciones_app/views.py

from django.shortcuts import render
from .models import Suscripcion # Importa tu modelo aquí

def index(request):
    suscripciones = Suscripcion.objects.all() # Obtiene todas las suscripciones
    context = {
        'suscripciones': suscripciones
    }
    return render(request, 'suscripciones_app/index.html', context)