from django.shortcuts import render

def menu_principal(request):
    """Vista para el menú principal del taller"""
    context = {
        'titulo': 'Taller Mecánico IA'
    }
    return render(request, 'menu_principal.html')
