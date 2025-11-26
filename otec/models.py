from django.db import models
from vehiculos.models import Vehiculo

class RevisionTecnica(models.Model):
    ESTADO_CHOICES = [
        ('aprobado', 'Aprobado'),
        ('condicional', 'Condicional'),
        ('rechazado', 'Rechazado'),
        ('pendiente', 'Pendiente'),
    ]
    
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='revisiones_tecnicas', verbose_name="Vehículo")
    fecha_revision = models.DateField(verbose_name="Fecha de Revisión")
    fecha_vencimiento = models.DateField(verbose_name="Fecha de Vencimiento")
    estado = models.CharField(max_length=15, choices=ESTADO_CHOICES, default='pendiente', verbose_name="Estado")
    observaciones = models.TextField(verbose_name="Observaciones", blank=True)
    numero_certificado = models.CharField(max_length=50, verbose_name="Número de Certificado", blank=True)
    centro_revision = models.CharField(max_length=200, verbose_name="Centro de Revisión", blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    
    class Meta:
        verbose_name = "Revisión Técnica"
        verbose_name_plural = "Revisiones Técnicas"
        ordering = ['-fecha_revision']
    
    def __str__(self):
        return f"OTEC - {self.vehiculo.patente} ({self.fecha_revision.strftime('%d/%m/%Y')})"
    
    @property
    def esta_vigente(self):
        from datetime import date
        return self.fecha_vencimiento >= date.today() and self.estado == 'aprobado'

