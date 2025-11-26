"""
Script para cargar datos de ejemplo en el sistema
Ejecutar con: python manage.py shell < cargar_datos_ejemplo.py
"""
from vehiculos.models import Vehiculo
from inventario.models import Repuesto
from datetime import date, timedelta

# Limpiar datos existentes
print("Limpiando datos existentes...")
Vehiculo.objects.all().delete()
Repuesto.objects.all().delete()

# Crear vehículos de ejemplo
print("Creando vehículos de ejemplo...")
vehiculos = [
    Vehiculo.objects.create(
        marca="Toyota",
        modelo="Corolla",
        patente="BBCD12",
        color="Blanco",
        año=2020,
        rut_dueño="12.345.678-9",
        nombre_dueño="Juan Pérez",
        telefono_dueño="+56912345678",
        email_dueño="juan.perez@email.com"
    ),
    Vehiculo.objects.create(
        marca="Chevrolet",
        modelo="Spark",
        patente="HHJK34",
        color="Rojo",
        año=2019,
        rut_dueño="98.765.432-1",
        nombre_dueño="María González",
        telefono_dueño="+56987654321",
        email_dueño="maria.gonzalez@email.com"
    ),
    Vehiculo.objects.create(
        marca="Nissan",
        modelo="Versa",
        patente="KLMN56",
        color="Negro",
        año=2021,
        rut_dueño="11.222.333-4",
        nombre_dueño="Pedro Soto",
        telefono_dueño="+56911222333",
        email_dueño="pedro.soto@email.com"
    ),
]
print(f"✓ {len(vehiculos)} vehículos creados")

# Crear repuestos de ejemplo
print("Creando repuestos de ejemplo...")
repuestos = [
    Repuesto.objects.create(
        nombre="Bujías",
        descripcion="Bujías de encendido universales",
        marca_compatible="Universal",
        modelo_compatible="Todos",
        padron="BU-003",
        stock=30,
        precio=3500,
        estante="C3"
    ),
    Repuesto.objects.create(
        nombre="Filtro de Aceite",
        descripcion="Componente esencial del sistema de lubricación del motor",
        marca_compatible="Toyota",
        modelo_compatible="Corolla",
        padron="FO-001",
        stock=15,
        precio=8500,
        estante="A1"
    ),
    Repuesto.objects.create(
        nombre="Pastillas de Freno",
        descripcion="Pastillas de freno delanteras",
        marca_compatible="Chevrolet",
        modelo_compatible="Spark",
        padron="PF-002",
        stock=8,
        precio=25000,
        estante="B2"
    ),
    Repuesto.objects.create(
        nombre="Aceite de Motor",
        descripcion="Aceite sintético 5W-30",
        marca_compatible="Universal",
        modelo_compatible="Todos",
        padron="AM-004",
        stock=50,
        precio=12000,
        estante="D1"
    ),
    Repuesto.objects.create(
        nombre="Batería",
        descripcion="Batería 12V 60Ah",
        marca_compatible="Universal",
        modelo_compatible="Todos",
        padron="BAT-005",
        stock=10,
        precio=65000,
        estante="E2"
    ),
]
print(f"✓ {len(repuestos)} repuestos creados")

print("\n✅ Datos de ejemplo cargados exitosamente!")
print("\nVehículos:")
for v in vehiculos:
    print(f"  - {v.marca} {v.modelo} ({v.patente})")
print("\nRepuestos:")
for r in repuestos:
    print(f"  - {r.nombre} (Stock: {r.stock}, Precio: ${r.precio})")
