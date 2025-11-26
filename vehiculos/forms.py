from django import forms
from .models import Vehiculo

class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = ['marca', 'modelo', 'patente', 'color', 'año', 'rut_dueño', 
                  'nombre_dueño', 'telefono_dueño', 'email_dueño']
        widgets = {
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Marca'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Modelo'}),
            'patente': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Patente'}),
            'color': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Color'}),
            'año': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Año'}),
            'rut_dueño': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'RUT/Pasaporte Dueño'}),
            'nombre_dueño': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del Dueño'}),
            'telefono_dueño': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono del Dueño'}),
            'email_dueño': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email del Dueño'}),
        }
