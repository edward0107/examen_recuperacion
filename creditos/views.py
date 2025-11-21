from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def creditos(request):
    # añade datos de créditos aquí
    info = {
        'alumno': 'Tu Nombre',
        'curso': 'Desarrollo Web',
        'docente': 'Nombre del docente',
    }
    return render(request, 'creditos/creditos.html', {'info': info})
