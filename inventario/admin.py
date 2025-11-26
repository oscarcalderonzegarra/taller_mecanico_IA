from django.contrib import admin
from .models import Repuesto

@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'padron', 'marca_compatible', 'modelo_compatible', 'stock', 'precio', 'estante']
    list_filter = ['marca_compatible', 'estante']
    search_fields = ['nombre', 'padron', 'marca_compatible', 'modelo_compatible']
    ordering = ['nombre']
    list_editable = ['stock', 'precio']

