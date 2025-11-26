from django.db import models

class Repuesto(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    descripcion = models.TextField(verbose_name="Descripción", blank=True)
    marca_compatible = models.CharField(max_length=100, verbose_name="Marca Compatible", blank=True)
    modelo_compatible = models.CharField(max_length=100, verbose_name="Modelo Compatible", blank=True)
    padron = models.CharField(max_length=20, unique=True, verbose_name="Padrón")
    stock = models.IntegerField(default=0, verbose_name="Stock")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    estante = models.CharField(max_length=10, verbose_name="Estante")
    imagen = models.ImageField(upload_to='repuestos/', blank=True, null=True, verbose_name="Imagen")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    
    class Meta:
        verbose_name = "Repuesto"
        verbose_name_plural = "Repuestos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} - {self.padron}"
    
    @property
    def disponible(self):
        return self.stock > 0

