from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventario_repuestos, name='inventario_repuestos'),
    path('buscar-externos/', views.buscar_repuestos_externos, name='buscar_repuestos_externos'),
    path('local-piezas/', views.local_piezas, name='local_piezas'),
]
