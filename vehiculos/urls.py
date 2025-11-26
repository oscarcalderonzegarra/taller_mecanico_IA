from django.urls import path
from . import views


urlpatterns = [
    path('', views.menu_principal, name='menu_principal'),
    path('registrar/', views.registrar_vehiculo, name='registrar_vehiculo'),
    path('listar/', views.listar_vehiculos, name='listar_vehiculos'),
    path('detalle/<int:pk>/', views.detalle_vehiculo, name='detalle_vehiculo'),
]
