from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from unfold.admin import ModelAdmin # <-- NUEVO
from .models import Perfil
from .forms import CustomUserCreationForm, CustomUserChangeForm

admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(UserAdmin, ModelAdmin): # <-- Agregamos ModelAdmin aquí
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User
    list_display = ['username', 'email', 'is_staff', 'get_cedula']
    
    def get_cedula(self, obj):
        if hasattr(obj, 'perfil'):
            return obj.perfil.cedula
        return "-"
    get_cedula.short_description = 'Cédula'

@admin.register(Perfil)
class PerfilAdmin(ModelAdmin): # <-- NUEVO
    list_display = ['usuario', 'rol', 'cedula']