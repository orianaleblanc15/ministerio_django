from django.db import models
from django.contrib.auth.models import User
from tierras.models import Tierra

class Incidencia(models.Model):
    ESTADOS = [
        ('reportada', 'Reportada'),
        ('en_revision', 'En Revisión'),
        ('resuelta', 'Resuelta'),
    ]
    
    TIPOS = [
        ('', 'Seleccione el tipo de incidencia'),
        ('plagas', 'Plagas y Enfermedades'),
        ('clima', 'Problemas Climáticos'),
        ('insumos', 'Falta de Insumos'),
        ('maquinaria', 'Falla de Maquinaria'),
        ('otros', 'Otros'),
    ]

    reportado_por = models.ForeignKey(User, on_delete=models.CASCADE)
    tierra = models.ForeignKey(Tierra, on_delete=models.CASCADE)
    
    # Aquí conectamos el campo con la lista TIPOS
    tipo = models.CharField(max_length=50, choices=TIPOS)
    
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='reportada')
    fecha_reporte = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # Usamos get_tipo_display() para que muestre el nombre bonito
        return f"{self.get_tipo_display()} - {self.tierra.nombre_finca}"