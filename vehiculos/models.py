from django.db import models

class Vehiculo(models.Model):
    marca = models.CharField(max_length=100, verbose_name="Marca")
    modelo = models.CharField(max_length=100, verbose_name="Modelo")
    patente = models.CharField(max_length=10, unique=True, verbose_name="Patente")
    color = models.CharField(max_length=50, verbose_name="Color")
    año = models.IntegerField(verbose_name="Año")
    rut_dueño = models.CharField(max_length=12, verbose_name="RUT/Pasaporte Dueño")
    nombre_dueño = models.CharField(max_length=200, verbose_name="Nombre del Dueño")
    telefono_dueño = models.CharField(max_length=15, verbose_name="Teléfono del Dueño")
    email_dueño = models.EmailField(verbose_name="Email del Dueño")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    
    class Meta:
        verbose_name = "Vehículo"
        verbose_name_plural = "Vehículos"
        ordering = ['-fecha_registro']
    
    def __str__(self):
        return f"{self.marca} {self.modelo} - {self.patente}"

