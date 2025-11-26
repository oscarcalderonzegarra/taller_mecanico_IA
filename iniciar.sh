#!/bin/bash

# Script de inicio rápido para Taller Mecánico IA
# Linux/Mac

echo "==========================================="
echo "   Taller Mecánico IA - Inicio Rápido"
echo "==========================================="
echo ""

# Colores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Verificar si Django está instalado
if ! python -c "import django" &> /dev/null; then
    echo "❌ Django no está instalado. Instalando dependencias..."
    pip install -r requirements.txt
fi

echo ""
echo -e "${BLUE}🚀 Iniciando servidor de desarrollo...${NC}"
echo ""
echo -e "${GREEN}✓${NC} La aplicación estará disponible en: ${BLUE}http://localhost:8000${NC}"
echo -e "${GREEN}✓${NC} Panel de administración: ${BLUE}http://localhost:8000/admin${NC}"
echo ""
echo "Presiona Ctrl+C para detener el servidor"
echo ""

python manage.py runserver
