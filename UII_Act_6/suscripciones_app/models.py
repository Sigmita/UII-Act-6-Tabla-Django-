# suscripciones_app/models.py

from django.db import models

class Suscripcion(models.Model):
    id_suscripcion = models.AutoField(primary_key=True) # ID automático y clave primaria
    id_usuario = models.CharField(max_length=100, unique=True, verbose_name="ID de Usuario") # Asumo un ID de usuario de texto
    fecha_inicio = models.DateField(auto_now_add=True, verbose_name="Fecha de Inicio") # Se guarda automáticamente al crear
    metodo_pago = models.CharField(max_length=50, verbose_name="Método de Pago")
    costo_mensual = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Costo Mensual") # Ej: 99.99

    def __str__(self):
        return f"Suscripción de {self.id_usuario} - {self.metodo_pago}"

    class Meta:
        verbose_name = "Suscripción"
        verbose_name_plural = "Suscripciones"
        ordering = ['-fecha_inicio'] # Ordenar por fecha de inicio descendente por defecto