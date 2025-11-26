# 🚀 Guía de Inicio Rápido - Taller Mecánico IA

## Inicio Rápido (3 pasos)

### 1. Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 2. Iniciar el Servidor

**Linux/Mac:**
```bash
./iniciar.sh
```

**Windows:**
```bash
iniciar.bat
```

**O manualmente:**
```bash
python manage.py runserver
```

### 3. Abrir en el Navegador
- Aplicación: http://localhost:8000
- Admin: http://localhost:8000/admin

## Datos de Ejemplo

El sistema viene con datos de ejemplo pre-cargados:

### Vehículos:
- Toyota Corolla (BBCD12)
- Chevrolet Spark (HHJK34)
- Nissan Versa (KLMN56)

### Repuestos:
- Bujías (Stock: 30, $3.500)
- Filtro de Aceite (Stock: 15, $8.500)
- Pastillas de Freno (Stock: 8, $25.000)
- Aceite de Motor (Stock: 50, $12.000)
- Batería (Stock: 10, $65.000)

## Crear Superusuario (Admin)

Para acceder al panel de administración:

```bash
python manage.py createsuperuser
```

Sigue las instrucciones en pantalla para crear tu usuario y contraseña.

## Estructura del Menú Principal

1. **Ingresar Vehículo** (Azul)
   - Registra nuevos vehículos con datos del propietario

2. **Inventario** (Naranja)
   - Gestiona el stock de repuestos
   - Búsqueda por marca/modelo o padrón

3. **OTEC** (Azul)
   - Consulta revisiones técnicas por patente
   - Historial de revisiones

4. **Local de Piezas** (Naranja)
   - Catálogo de repuestos disponibles
   - Vista de cliente para compras

5. **Escáner IA** (Azul)
   - **Escanear Pieza**: Identifica repuestos por imagen
   - **Diagnosticar Vehículo**: Diagnóstico automático

## Características del Escáner IA

### Escanear Pieza
1. Haz clic en "Escanear Pieza"
2. Sube una imagen de la pieza
3. El sistema identificará:
   - Nombre del repuesto
   - Descripción y función
   - Compatibilidad
   - Código de referencia

### Diagnosticar Vehículo
1. Haz clic en "Diagnosticar Vehículo"
2. Selecciona un vehículo o sube una imagen
3. Obtendrás:
   - Nivel de prioridad
   - Lista de tareas recomendadas
   - Estimación de costos

## Navegación

- **Volver al menú**: Usa el botón con flecha en la esquina superior izquierda
- **Editar**: Botón verde en la esquina superior derecha
- **Búsqueda**: Campos de búsqueda en inventario y OTEC

## Gestión desde el Admin

Accede a http://localhost:8000/admin para:

- Ver y editar todos los registros
- Agregar nuevos vehículos y repuestos
- Gestionar diagnósticos y revisiones técnicas
- Exportar datos

## Solución de Problemas Comunes

### Error: "No module named django"
```bash
pip install django pillow
```

### Error: "Table doesn't exist"
```bash
python manage.py migrate
```

### Error: "Port already in use"
```bash
# Usa otro puerto
python manage.py runserver 8001
```

### Recargar datos de ejemplo
```bash
python manage.py shell < cargar_datos_ejemplo.py
```

## Personalización Rápida

### Cambiar colores del tema
Edita `static/css/styles.css`:
```css
:root {
    --color-azul-primario: #2563EB;  /* Tu color azul */
    --color-naranja-primario: #F97316;  /* Tu color naranja */
}
```

### Agregar más repuestos
1. Ve al admin: http://localhost:8000/admin/inventario/repuesto/add/
2. Completa el formulario
3. Guarda

## Próximos Pasos

1. Crear tu superusuario
2. Explorar el menú principal
3. Probar el escáner IA
4. Agregar tus propios vehículos y repuestos
5. Revisar el README.md para funcionalidades avanzadas

## Comandos Útiles

```bash
# Ver todos los comandos disponibles
python manage.py help

# Crear un backup de la base de datos
python manage.py dumpdata > backup.json

# Restaurar desde un backup
python manage.py loaddata backup.json

# Abrir la shell de Django
python manage.py shell

# Verificar problemas
python manage.py check
```

---

**¡Listo para usar!** 🎉

Para más información, consulta el archivo README.md completo.
