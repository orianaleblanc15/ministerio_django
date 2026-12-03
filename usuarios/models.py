from django.db import models
from django.contrib.auth.models import User

class Perfil(models.Model):
    ROLES = (
        ('productor', 'Productor'),
        ('funcionario', 'Funcionario'),
    )
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=20, choices=ROLES, default='productor')
    cedula = models.CharField(max_length=20, unique=True, null=True, blank=True, verbose_name="Cédula de Identidad")

    def __str__(self):
        return f"{self.usuario.username} - {self.rol}"