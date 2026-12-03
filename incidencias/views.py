from django.shortcuts import render, redirect
from .models import Incidencia
from .forms import IncidenciaForm
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def lista_incidencias(request):
    if request.method == 'POST':
        # Le pasamos el usuario al formulario para que filtre las tierras
        form = IncidenciaForm(request.POST, user=request.user)
        if form.is_valid():
            nueva_incidencia = form.save(commit=False)
            nueva_incidencia.reportado_por = request.user
            nueva_incidencia.save()
            return redirect('lista_incidencias')
    else:
        form = IncidenciaForm(user=request.user)

    # --- LÓGICA DE ROLES ---
    es_funcionario = request.user.is_staff or (hasattr(request.user, 'perfil') and request.user.perfil.rol == 'funcionario')
    
    if es_funcionario:
        incidencias = Incidencia.objects.all().order_by('-fecha_reporte')
    else:
        incidencias = Incidencia.objects.filter(reportado_por=request.user).order_by('-fecha_reporte')
    # -----------------------

    return render(request, 'incidencias.html', {'incidencias': incidencias, 'form': form})