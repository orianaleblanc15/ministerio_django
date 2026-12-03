from django import forms
from .models import Tierra

class TierraForm(forms.ModelForm):
    class Meta:
        model = Tierra
        fields = ['nombre_finca', 'hectareas', 'ubicacion', 'rubro_principal']
        
        widgets = {
            'nombre_finca': forms.TextInput(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all', 'placeholder': 'Ej: Finca La Esperanza'}),
            'hectareas': forms.NumberInput(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all', 'step': '0.01', 'min': '0.01'}),
            'ubicacion': forms.TextInput(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all', 'placeholder': 'Ej: Municipio, Estado'}),
            'rubro_principal': forms.Select(attrs={'class': 'w-full bg-[#0f172a] border border-white/10 rounded-lg p-2.5 text-white focus:outline-none focus:border-emerald-500 transition-all'}),
        }
        
        # Mensajes de error personalizados
        error_messages = {
            'hectareas': {
                  'min_value': 'Las hectáreas deben ser mayores a cero.', # <-- Cambia 'min' por 'min_value'
                'invalid': 'Ingrese un número válido.'
            }
        }