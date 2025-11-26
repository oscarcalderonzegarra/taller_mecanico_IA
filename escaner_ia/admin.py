from django.contrib import admin
from .models import EscanerPieza, DiagnosticoVehiculo

@admin.register(EscanerPieza)
class EscanerPiezaAdmin(admin.ModelAdmin):
    list_display = ['nombre_identificado', 'codigo', 'confianza', 'fecha_escaneo']
    list_filter = ['fecha_escaneo']
    search_fields = ['nombre_identificado', 'codigo']
    ordering = ['-fecha_escaneo']

@admin.register(DiagnosticoVehiculo)
class DiagnosticoVehiculoAdmin(admin.ModelAdmin):
    list_display = ['vehiculo', 'tipo_diagnostico', 'prioridad', 'fecha_diagnostico', 'realizado']
    list_filter = ['prioridad', 'realizado', 'fecha_diagnostico']
    search_fields = ['vehiculo__patente', 'tipo_diagnostico']
    ordering = ['-fecha_diagnostico']
    list_editable = ['realizado']

