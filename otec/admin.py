from django.contrib import admin
from .models import RevisionTecnica

@admin.register(RevisionTecnica)
class RevisionTecnicaAdmin(admin.ModelAdmin):
    list_display = ['vehiculo', 'fecha_revision', 'fecha_vencimiento', 'estado', 'esta_vigente']
    list_filter = ['estado', 'fecha_revision', 'fecha_vencimiento']
    search_fields = ['vehiculo__patente', 'numero_certificado']
    ordering = ['-fecha_revision']
    
    def esta_vigente(self, obj):
        return obj.esta_vigente
    esta_vigente.boolean = True
    esta_vigente.short_description = 'Vigente'

