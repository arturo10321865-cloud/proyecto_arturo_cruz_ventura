from django.shortcuts import render

# Create your views here.
def index(request):
    """Página de inicio del LMS"""
    contexto = {
        'total_cursos': 4,
        'total_estudiantes': 1250,
        'total_instructores': 12,
    }
    return render(request, 'cursos/index.html', contexto)