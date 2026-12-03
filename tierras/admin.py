from django.contrib import admin
from unfold.admin import ModelAdmin # <-- NUEVO
from .models import Tierra

@admin.register(Tierra)
class TierraAdmin(ModelAdmin): # <-- NUEVO
    list_display = ['nombre_finca', 'dueño', 'hectareas', 'rubro_principal', 'ubicacion']
    search_fields = ['nombre_finca', 'dueño__username']