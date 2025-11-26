from django import forms
from .models import EscanerPieza, DiagnosticoVehiculo

class EscanerPiezaForm(forms.ModelForm):
    class Meta:
        model = EscanerPieza
        fields = ['imagen']
        widgets = {
            'imagen': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }

class DiagnosticoVehiculoForm(forms.ModelForm):
    class Meta:
        model = DiagnosticoVehiculo
        fields = ['vehiculo', 'imagen']
        widgets = {
            'vehiculo': forms.Select(attrs={'class': 'form-control'}),
            'imagen': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }
