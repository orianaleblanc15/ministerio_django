from django.shortcuts import render, redirect
from .models import Tierra
from .forms import TierraForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404


@login_required(login_url='login')
def lista_tierras(request):
    if request.method == 'POST':
        form = TierraForm(request.POST)
        if form.is_valid():
            nueva_tierra = form.save(commit=False)
            nueva_tierra.dueño = request.user
            nueva_tierra.save()
            return redirect('lista_tierras')
    else:
        form = TierraForm()

    # --- LÓGICA DE ROLES ---
    es_funcionario = request.user.is_staff or (hasattr(request.user, 'perfil') and request.user.perfil.rol == 'funcionario')
    
    if es_funcionario:
        tierras = Tierra.objects.all().order_by('-fecha_registro')
    else:
        tierras = Tierra.objects.filter(dueño=request.user).order_by('-fecha_registro')
    # -----------------------

    return render(request, 'tierras.html', {'tierras': tierras, 'form': form})

@login_required(login_url='login')
def eliminar_tierra(request, tierra_id):
    # Buscamos la tierra
    tierra = get_object_or_404(Tierra, id=tierra_id)
    
    # SEGURIDAD: Solo el dueño o un funcionario pueden borrar
    es_funcionario = request.user.is_staff or (hasattr(request.user, 'perfil') and request.user.perfil.rol == 'funcionario')
    if request.user == tierra.dueño or es_funcionario:
        tierra.delete()
        
    return redirect('lista_tierras')

@login_required(login_url='login')
def editar_tierra(request, tierra_id):
    tierra = get_object_or_404(Tierra, id=tierra_id)
    
    # SEGURIDAD: Solo el dueño o un funcionario pueden editar
    es_funcionario = request.user.is_staff or (hasattr(request.user, 'perfil') and request.user.perfil.rol == 'funcionario')
    if request.user != tierra.dueño and not es_funcionario:
        return redirect('lista_tierras') # Si no tiene permiso, lo pateamos

    if request.method == 'POST':
        # Le pasamos la instancia para que actualice, no que cree otra
        form = TierraForm(request.POST, instance=tierra)
        if form.is_valid():
            form.save()
            return redirect('lista_tierras')
    else:
        # Si es GET, le pasamos los datos actuales de la tierra al formulario
        form = TierraForm(instance=tierra)

    # Traemos todas las tierras para la tabla de fondo
    if es_funcionario:
        tierras = Tierra.objects.all().order_by('-fecha_registro')
    else:
        tierras = Tierra.objects.filter(dueño=request.user).order_by('-fecha_registro')

    # Enviamos 'editando' para que el HTML sepa que debe abrir el modal
    return render(request, 'tierras.html', {'tierras': tierras, 'form': form, 'editando': True})

@login_required(login_url='login')
def editar_tierra(request, tierra_id):
    tierra = get_object_or_404(Tierra, id=tierra_id)
    
    # SEGURIDAD: Solo el dueño o un funcionario pueden editar
    es_funcionario = request.user.is_staff or (hasattr(request.user, 'perfil') and request.user.perfil.rol == 'funcionario')
    if request.user != tierra.dueño and not es_funcionario:
        return redirect('lista_tierras')

    if request.method == 'POST':
        form = TierraForm(request.POST, instance=tierra)
        if form.is_valid():
            form.save()
            return redirect('lista_tierras')
    else:
        form = TierraForm(instance=tierra) # Carga los datos actuales

    if es_funcionario:
        tierras = Tierra.objects.all().order_by('-fecha_registro')
    else:
        tierras = Tierra.objects.filter(dueño=request.user).order_by('-fecha_registro')

    # Enviamos 'editando': True para que el HTML sepa que debe abrir el modal
    return render(request, 'tierras.html', {'tierras': tierras, 'form': form, 'editando': True})