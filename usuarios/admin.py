from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Perfil
from .forms import CustomUserCreationForm, CustomUserChangeForm

# Desregistramos el User admin por defecto
admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User
    
    # Mostramos la cédula en la lista de usuarios
    list_display = ['username', 'email', 'is_staff', 'get_cedula']

    # NUEVO: Forzamos los campos que queremos ver al editar un usuario
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Información Personal', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Fechas Importantes', {'fields': ('last_login', 'date_joined')}),
    )

    # NUEVO: Forzamos los campos que queremos ver al CREAR un usuario
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2'),
        }),
    )

    def get_cedula(self, obj):
        if hasattr(obj, 'perfil'):
            return obj.perfil.cedula
        return "-"
    get_cedula.short_description = 'Cédula'

# Registramos el perfil
admin.site.register(Perfil)