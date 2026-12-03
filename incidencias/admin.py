from django.contrib import admin
from unfold.admin import ModelAdmin # <-- NUEVO
from .models import Incidencia

@admin.register(Incidencia)
class IncidenciaAdmin(ModelAdmin): # <-- NUEVO
    list_display = ['tipo', 'tierra', 'reportado_por', 'estado']
    list_filter = ['estado', 'tipo']