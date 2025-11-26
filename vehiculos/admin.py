from django.contrib import admin
from .models import Vehiculo

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ['patente', 'marca', 'modelo', 'año', 'nombre_dueño', 'fecha_registro']
    list_filter = ['marca', 'año']
    search_fields = ['patente', 'marca', 'modelo', 'nombre_dueño', 'rut_dueño']
    ordering = ['-fecha_registro']

