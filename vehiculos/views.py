from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Vehiculo
from .forms import VehiculoForm

def menu_principal(request):
    return render(request, 'vehiculos/menu_principal.html')



def registrar_vehiculo(request):
    """Vista para registrar un nuevo vehículo"""
    if request.method == 'POST':
        form = VehiculoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vehículo registrado exitosamente')
            return redirect('menu_principal')
    else:
        form = VehiculoForm()
    
    context = {
        'form': form,
        'titulo': 'Registrar Vehículo'
    }
    return render(request, 'vehiculos/registrar_vehiculo.html', context)

def listar_vehiculos(request):
    """Vista para listar todos los vehículos"""
    vehiculos = Vehiculo.objects.all()
    context = {
        'vehiculos': vehiculos,
        'titulo': 'Lista de Vehículos'
    }
    return render(request, 'vehiculos/listar_vehiculos.html', context)

def detalle_vehiculo(request, pk):
    """Vista para ver detalles de un vehículo"""
    vehiculo = get_object_or_404(Vehiculo, pk=pk)
    context = {
        'vehiculo': vehiculo,
        'titulo': f'Detalles de {vehiculo.patente}'
    }
    return render(request, 'vehiculos/detalle_vehiculo.html', context)

