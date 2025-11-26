from django.urls import path
from . import views

urlpatterns = [
    path('', views.escaner_ia_menu, name='escaner_ia_menu'),
    path('escanear-pieza/', views.escanear_pieza, name='escanear_pieza'),
    path('pieza/<int:pk>/', views.detalle_escaneo_pieza, name='detalle_escaneo_pieza'),
    path('diagnosticar-vehiculo/', views.diagnosticar_vehiculo, name='diagnosticar_vehiculo'),
    path('diagnostico/<int:pk>/', views.detalle_diagnostico, name='detalle_diagnostico'),
]
