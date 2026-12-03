from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from tierras.models import Tierra
from incidencias.models import Incidencia
from .models import Perfil

# --- VISTAS DE AUTENTICACIÓN ---
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Usuario o contraseña incorrectos'})
            
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')


# --- VISTAS PRINCIPALES ---
@login_required(login_url='login')
def home(request):
    # Lógica de Roles
    es_funcionario = request.user.is_staff or (hasattr(request.user, 'perfil') and request.user.perfil.rol == 'funcionario')

    if es_funcionario:
        # Funcionario ve todo el país
        total_productores = User.objects.filter(perfil__rol='productor').count()
        total_tierras = Tierra.objects.count()
        total_incidencias = Incidencia.objects.filter(estado='reportada').count()
        ultimas_tierras = Tierra.objects.all().order_by('-fecha_registro')[:3]
    else:
        # Productor solo ve lo suyo
        total_productores = 1 # Solo se cuenta a él mismo
        total_tierras = Tierra.objects.filter(dueño=request.user).count()
        total_incidencias = Incidencia.objects.filter(reportado_por=request.user, estado='reportada').count()
        ultimas_tierras = Tierra.objects.filter(dueño=request.user).order_by('-fecha_registro')[:3]

    contexto = {
        'total_productores': total_productores,
        'total_tierras': total_tierras,
        'total_incidencias': total_incidencias,
        'ultimas_tierras': ultimas_tierras,
    }

    return render(request, 'home.html', contexto)


@login_required(login_url='login')
def lista_productores(request):
    # Solo muestra la lista de productores
    perfiles = Perfil.objects.filter(rol='productor')
    return render(request, 'productores.html', {'perfiles': perfiles})