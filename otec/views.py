from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from vehiculos.models import Vehiculo
from .models import RevisionTecnica

def buscar_otec(request):
    """Vista para buscar información de OTEC por patente"""
    resultado = None
    
    if request.method == 'GET' and request.GET.get('patente'):
        patente = request.GET.get('patente', '').upper()
        
        try:
            vehiculo = Vehiculo.objects.get(patente=patente)
            revisiones = vehiculo.revisiones_tecnicas.all()
            resultado = {
                'vehiculo': vehiculo,
                'revisiones': revisiones,
                'tiene_revision_vigente': any(r.esta_vigente for r in revisiones)
            }
        except Vehiculo.DoesNotExist:
            messages.error(request, f'No se encontró vehículo con patente {patente}')
    
    context = {
        'resultado': resultado,
        'titulo': 'Buscar OTEC'
    }
    return render(request, 'otec/buscar_otec.html', context)

def listar_otec(request):
    """Vista para listar todas las revisiones técnicas"""
    revisiones = RevisionTecnica.objects.all()
    
    context = {
        'revisiones': revisiones,
        'titulo': 'Revisiones Técnicas (OTEC)'
    }
    return render(request, 'otec/listar_otec.html', context)

