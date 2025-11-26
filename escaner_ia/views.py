from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import EscanerPieza, DiagnosticoVehiculo
from .forms import EscanerPiezaForm, DiagnosticoVehiculoForm
import random

def escaner_ia_menu(request):
    """Vista para el menú del escáner IA"""
    context = {
        'titulo': 'Escáner IA'
    }
    return render(request, 'escaner_ia/menu_escaner.html', context)

def escanear_pieza(request):
    """Vista para escanear y reconocer piezas con IA"""
    if request.method == 'POST':
        form = EscanerPiezaForm(request.POST, request.FILES)
        if form.is_valid():
            escaneo = form.save(commit=False)
            
            # Simulación de reconocimiento con IA
            # En producción, aquí se integraría un modelo de ML
            escaneo.nombre_identificado = "Filtro de Aceite"
            escaneo.descripcion = "Componente esencial del sistema de lubricación del motor. Filtra impurezas del aceite para proteger las piezas internas del motor."
            escaneo.compatibilidad = "Toyota Corolla 2018-2023"
            escaneo.codigo = "FO-001"
            escaneo.confianza = random.uniform(85, 98)
            
            escaneo.save()
            return redirect('detalle_escaneo_pieza', pk=escaneo.pk)
    else:
        form = EscanerPiezaForm()
    
    context = {
        'form': form,
        'titulo': 'Escanear Pieza'
    }
    return render(request, 'escaner_ia/escanear_pieza.html', context)

def detalle_escaneo_pieza(request, pk):
    """Vista para ver el resultado del escaneo de una pieza"""
    escaneo = get_object_or_404(EscanerPieza, pk=pk)
    
    context = {
        'escaneo': escaneo,
        'titulo': 'Resultado del Escaneo'
    }
    return render(request, 'escaner_ia/detalle_escaneo_pieza.html', context)

def diagnosticar_vehiculo(request):
    """Vista para diagnosticar vehículos con IA"""
    if request.method == 'POST':
        form = DiagnosticoVehiculoForm(request.POST, request.FILES)
        if form.is_valid():
            diagnostico = form.save(commit=False)
            
            # Simulación de diagnóstico con IA
            # En producción, aquí se integraría un modelo de ML
            diagnostico.tipo_diagnostico = "Mantenimiento Preventivo Recomendado"
            diagnostico.prioridad = "media"
            diagnostico.tareas_recomendadas = """• Cambio de aceite y filtro
• Revisión de frenos
• Rotación de neumáticos
• Inspección de suspensión
• Verificación de niveles de fluidos"""
            diagnostico.costo_minimo = 85000
            diagnostico.costo_maximo = 120000
            
            diagnostico.save()
            return redirect('detalle_diagnostico', pk=diagnostico.pk)
    else:
        form = DiagnosticoVehiculoForm()
    
    context = {
        'form': form,
        'titulo': 'Diagnosticar Vehículo'
    }
    return render(request, 'escaner_ia/diagnosticar_vehiculo.html', context)

def detalle_diagnostico(request, pk):
    """Vista para ver el resultado del diagnóstico"""
    diagnostico = get_object_or_404(DiagnosticoVehiculo, pk=pk)
    
    # Convertir tareas a lista
    tareas = diagnostico.tareas_recomendadas.split('\n')
    tareas = [t.strip() for t in tareas if t.strip()]
    
    context = {
        'diagnostico': diagnostico,
        'tareas': tareas,
        'titulo': 'Resultado del Diagnóstico'
    }
    return render(request, 'escaner_ia/detalle_diagnostico.html', context)

