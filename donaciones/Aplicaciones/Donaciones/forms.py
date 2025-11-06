from django import forms
from .models import Donante
from .models import Causa
from .models import Donacion

class DonanteForm(forms.ModelForm):
    class Meta:
        model = Donante
        fields = '__all__'  # Incluye todos los campos del modelo Donante

class CausaForm(forms.ModelForm):
    class Meta:
        model = Causa
        fields = '__all__'  # Incluye todos los campos del modelo Donante

class DonacionForm(forms.ModelForm):
    class Meta:
        model = Donacion
        fields = '__all__'  # Incluye todos los campos del modelo Donante
