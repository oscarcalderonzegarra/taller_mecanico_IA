from django.urls import path
from . import views

urlpatterns = [
    path('buscar/', views.buscar_otec, name='buscar_otec'),
    path('listar/', views.listar_otec, name='listar_otec'),
]
