from django import forms
from .models import Incidencia, Tierra

class IncidenciaForm(forms.ModelForm):
    class Meta:
        model = Incidencia
        fields = ['tierra', 'tipo', 'descripcion']
        
        widgets = {
            'tierra': forms.Select(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all'}),
            'tipo': forms.Select(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all'}),
            'descripcion': forms.Textarea(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all', 'rows': 3, 'placeholder': 'Describe el problema detalladamente...'}),
        }

    def __init__(self, *args, **kwargs):
        # Capturamos al usuario que viene desde la vista
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        self.fields['tierra'].empty_label = "Seleccione una tierra"
        
        if user:
            # Si no es funcionario ni superusuario, solo le mostramos SUS tierras
            es_funcionario = user.is_staff or (hasattr(user, 'perfil') and user.perfil.rol == 'funcionario')
            if not es_funcionario:
                self.fields['tierra'].queryset = Tierra.objects.filter(dueño=user)