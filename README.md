# Taller Mecánico IA

Sistema de gestión para talleres mecánicos con funcionalidades de inteligencia artificial para identificación de piezas y diagnóstico de vehículos.

## Características

### Módulos Principales

1. **Gestión de Vehículos**
   - Registro de vehículos con información del propietario
   - Historial de mantenimiento
   - Búsqueda por patente

2. **Inventario de Repuestos**
   - Gestión completa de stock
   - Búsqueda por marca, modelo y padrón
   - Control de ubicación en estantes
   - Sistema de precios

3. **Escáner IA**
   - **Escanear Pieza**: Identificación automática de repuestos mediante imágenes
   - **Diagnosticar Vehículo**: Diagnóstico automático y recomendaciones de mantenimiento
   - Estimación de costos de reparación

4. **OTEC (Revisión Técnica)**
   - Búsqueda de información de revisión técnica por patente
   - Historial de revisiones
   - Control de vencimientos

5. **Local de Piezas**
   - Catálogo de repuestos disponibles para venta
   - Información de stock en tiempo real

## Tecnologías Utilizadas

- **Backend**: Django 5.2
- **Base de Datos**: SQLite (por defecto, configurable para PostgreSQL/MySQL)
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Iconos**: Font Awesome 6

## Instalación

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar o extraer el proyecto**
   ```bash
   cd taller_mecanico_ia
   ```

2. **Instalar dependencias**
   ```bash
   pip install django pillow
   ```

3. **Aplicar migraciones** (si no están aplicadas)
   ```bash
   python manage.py migrate
   ```

4. **Cargar datos de ejemplo** (opcional)
   ```bash
   python manage.py shell < cargar_datos_ejemplo.py
   ```

5. **Crear superusuario para el admin**
   ```bash
   python manage.py createsuperuser
   ```

6. **Iniciar el servidor**
   ```bash
   python manage.py runserver
   ```

7. **Acceder a la aplicación**
   - Aplicación web: http://localhost:8000
   - Panel de administración: http://localhost:8000/admin

## Uso del Sistema

### Menú Principal

Desde el menú principal puedes acceder a:

- **Ingresar Vehículo**: Registra un nuevo vehículo en el sistema
- **Inventario**: Gestiona el inventario de repuestos
- **OTEC**: Consulta información de revisión técnica
- **Local de Piezas**: Catálogo de repuestos disponibles
- **Escáner IA**: Utiliza la IA para identificar piezas o diagnosticar vehículos

### Funcionalidades del Escáner IA

#### Escanear Pieza
1. Sube una imagen de la pieza
2. El sistema identificará automáticamente:
   - Nombre del repuesto
   - Descripción y función
   - Compatibilidad con vehículos
   - Código de referencia

#### Diagnosticar Vehículo
1. Selecciona un vehículo o sube una imagen
2. El sistema generará:
   - Tipo de diagnóstico
   - Nivel de prioridad
   - Tareas recomendadas
   - Estimación de costos

### Panel de Administración

El panel de administración de Django permite:

- Gestionar vehículos, repuestos, diagnósticos y revisiones técnicas
- Crear, editar y eliminar registros
- Búsqueda y filtrado avanzado
- Exportación de datos

## Estructura del Proyecto

```
taller_mecanico_ia/
├── taller_mecanico_ia/      # Configuración del proyecto
│   ├── settings.py          # Configuración
│   ├── urls.py              # URLs principales
│   └── views.py             # Vistas principales
├── vehiculos/               # App de gestión de vehículos
├── inventario/              # App de inventario de repuestos
├── escaner_ia/              # App de escáner IA
├── otec/                    # App de revisión técnica
├── templates/               # Plantillas HTML
├── static/                  # Archivos estáticos (CSS, JS, imágenes)
├── media/                   # Archivos subidos por usuarios
└── manage.py                # Script de gestión de Django
```

## Personalización

### Colores del Sistema

Los colores principales se pueden modificar en `static/css/styles.css`:

```css
:root {
    --color-azul-primario: #2563EB;
    --color-naranja-primario: #F97316;
    --color-verde: #22C55E;
}
```

### Agregar Nuevos Repuestos

1. Desde el panel de administración: `/admin/inventario/repuesto/add/`
2. O mediante código Python en la shell de Django

### Configurar Base de Datos

Para usar PostgreSQL o MySQL, modifica `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'taller_db',
        'USER': 'tu_usuario',
        'PASSWORD': 'tu_contraseña',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Desarrollo Futuro

El sistema está preparado para integrar:

- **Machine Learning real**: Actualmente simula IA, pero puede conectarse a modelos de ML
- **APIs externas**: Integración con proveedores de repuestos
- **Sistema de facturación**: Generar facturas y órdenes de trabajo
- **Notificaciones**: Alertas de stock bajo, vencimientos OTEC, etc.
- **App móvil**: Versión móvil con React Native o Flutter

## Soporte

Para reportar problemas o sugerencias, contacta al desarrollador del proyecto.

## Licencia

Este proyecto es de código abierto y está disponible para uso educativo y comercial.

---

**Desarrollado con Django** 🐍 | **IA para Talleres Mecánicos** 🚗🔧
