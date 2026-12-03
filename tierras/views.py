from django.shortcuts import render, redirect
from .models import Tierra
from .forms import TierraForm
from django.contrib.auth.decorators import login_required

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