from django.db import models
from vehiculos.models import Vehiculo

class EscanerPieza(models.Model):
    imagen = models.ImageField(upload_to='escaneos/piezas/', verbose_name="Imagen de la Pieza")
    nombre_identificado = models.CharField(max_length=200, verbose_name="Nombre Identificado", blank=True)
    descripcion = models.TextField(verbose_name="Descripción", blank=True)
    funcion = models.TextField(verbose_name="Función", blank=True)
    compatibilidad = models.CharField(max_length=200, verbose_name="Compatibilidad", blank=True)
    codigo = models.CharField(max_length=50, verbose_name="Código", blank=True)
    confianza = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Confianza %", default=0)
    fecha_escaneo = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Escaneo")
    
    class Meta:
        verbose_name = "Escaneo de Pieza"
        verbose_name_plural = "Escaneos de Piezas"
        ordering = ['-fecha_escaneo']
    
    def __str__(self):
        return f"Escaneo - {self.nombre_identificado} ({self.fecha_escaneo.strftime('%d/%m/%Y %H:%M')})"

class DiagnosticoVehiculo(models.Model):
    PRIORIDAD_CHOICES = [
        ('baja', 'Baja'),
        ('media', 'Media'),
        ('alta', 'Alta'),
        ('urgente', 'Urgente'),
    ]
    
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='diagnosticos', verbose_name="Vehículo", null=True, blank=True)
    imagen = models.ImageField(upload_to='escaneos/vehiculos/', verbose_name="Imagen del Vehículo", blank=True, null=True)
    tipo_diagnostico = models.CharField(max_length=100, verbose_name="Tipo de Diagnóstico", default="Mantenimiento Preventivo")
    prioridad = models.CharField(max_length=10, choices=PRIORIDAD_CHOICES, default='media', verbose_name="Prioridad")
    tareas_recomendadas = models.TextField(verbose_name="Tareas Recomendadas")
    costo_minimo = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Costo Mínimo")
    costo_maximo = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Costo Máximo")
    observaciones = models.TextField(verbose_name="Observaciones", blank=True)
    fecha_diagnostico = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Diagnóstico")
    realizado = models.BooleanField(default=False, verbose_name="Realizado")
    
    class Meta:
        verbose_name = "Diagnóstico de Vehículo"
        verbose_name_plural = "Diagnósticos de Vehículos"
        ordering = ['-fecha_diagnostico']
    
    def __str__(self):
        vehiculo_str = str(self.vehiculo) if self.vehiculo else "Sin vehículo"
        return f"Diagnóstico - {vehiculo_str} ({self.fecha_diagnostico.strftime('%d/%m/%Y')})"
    
    @property
    def costo_estimado(self):
        return f"${self.costo_minimo:,.0f} - ${self.costo_maximo:,.0f}"

