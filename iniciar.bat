@echo off
REM Script de inicio rápido para Taller Mecánico IA
REM Windows

echo ===========================================
echo    Taller Mecánico IA - Inicio Rápido
echo ===========================================
echo.

REM Verificar si Django está instalado
python -c "import django" 2>nul
if errorlevel 1 (
    echo Django no está instalado. Instalando dependencias...
    pip install -r requirements.txt
)

echo.
echo Iniciando servidor de desarrollo...
echo.
echo La aplicación estará disponible en: http://localhost:8000
echo Panel de administración: http://localhost:8000/admin
echo.
echo Presiona Ctrl+C para detener el servidor
echo.

python manage.py runserver
