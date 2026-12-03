from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator # <-- LA LÍNEA QUE FALTABA

class Tierra(models.Model):
    RUBROS = [
        ('', 'Seleccione un rubro'),
        ('vegetales', 'Vegetales'),
        ('ganaderia', 'Ganadería'),
        ('cereales', 'Cereales'),
        ('frutales', 'Frutales'),
        ('cafe', 'Café'),
        ('cacao', 'Cacao'),
        ('otros', 'Otros'),
    ]

    dueño = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre_finca = models.CharField(max_length=150)
    
    # Validación: Mínimo 0.01 hectáreas
    hectareas = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0.01)] 
    )
    
    ubicacion = models.CharField(max_length=200)
    rubro_principal = models.CharField(max_length=100, choices=RUBROS)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre_finca