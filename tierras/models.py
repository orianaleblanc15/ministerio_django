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

    ESTADOS = [
        ('', 'Seleccione un estado'),
        ('amazonas', 'Amazonas'),
        ('anzoategui', 'Anzoátegui'),
        ('apure', 'Apure'),
        ('aragua', 'Aragua'),
        ('barinas', 'Barinas'),
        ('bolivar', 'Bolívar'),
        ('carabobo', 'Carabobo'),
        ('cojedes', 'Cojedes'),
        ('delta_amacuro', 'Delta Amacuro'),
        ('falcon', 'Falcón'),
        ('guarico', 'Guárico'),
        ('lara', 'Lara'),
        ('merida', 'Mérida'),
        ('miranda', 'Miranda'),
        ('monagas', 'Monagas'),
        ('nueva_esparta', 'Nueva Esparta'),
        ('portuguesa', 'Portuguesa'),
        ('sucre', 'Sucre'),
        ('tachira', 'Táchira'),
        ('trujillo', 'Trujillo'),
        ('vargas', 'La Guaira'),
        ('yaracuy', 'Yaracuy'),
        ('zulia', 'Zulia'),
        ('distrito_capital', 'Distrito Capital'),
        ('dependencias_federales', 'Dependencias Federales'),
    ]


    dueño = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre_finca = models.CharField(max_length=150)
    hectareas = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0.01)] 
    )
    
    ubicacion = models.CharField(max_length=100, choices=ESTADOS, verbose_name="Estado")
    rubro_principal = models.CharField(max_length=100, choices=RUBROS)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre_finca