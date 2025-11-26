from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Repuesto
from .forms import RepuestoForm

def inventario_repuestos(request):
    """Vista para el inventario de repuestos"""
    repuestos = Repuesto.objects.all()
    
    # Filtros de búsqueda
    marca_modelo = request.GET.get('marca_modelo', '')
    padron = request.GET.get('padron', '')
    
    if marca_modelo:
        repuestos = repuestos.filter(
            Q(marca_compatible__icontains=marca_modelo) |
            Q(modelo_compatible__icontains=marca_modelo) |
            Q(nombre__icontains=marca_modelo)
        )
    
    if padron:
        repuestos = repuestos.filter(padron__icontains=padron)
    
    context = {
        'repuestos': repuestos,
        'total_repuestos': repuestos.count(),
        'marca_modelo': marca_modelo,
        'padron': padron,
        'titulo': 'Inventario de Repuestos'
    }
    return render(request, 'inventario/inventario_repuestos.html', context)

def buscar_repuestos_externos(request):
    """Vista para buscar repuestos en proveedores externos"""
    resultados = []
    
    if request.method == 'GET' and (request.GET.get('marca_modelo') or request.GET.get('padron')):
        marca_modelo = request.GET.get('marca_modelo', '')
        padron = request.GET.get('padron', '')
        
        # Aquí se integraría con APIs de proveedores externos
        # Por ahora mostramos mensaje informativo
        messages.info(request, 'Función de búsqueda externa en desarrollo')
    
    context = {
        'resultados': resultados,
        'titulo': 'Buscar Repuestos Externos'
    }
    return render(request, 'inventario/buscar_repuestos_externos.html', context)

def local_piezas(request):
    """Vista para el local de piezas (catálogo de compras)"""
    repuestos_disponibles = Repuesto.objects.filter(stock__gt=0)
    
    context = {
        'repuestos': repuestos_disponibles,
        'titulo': 'Local de Piezas'
    }
    return render(request, 'inventario/local_piezas.html', context)

