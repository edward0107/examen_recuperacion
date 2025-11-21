from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import CrearUsuarioForm
from django.views.decorators.http import require_POST

def login_view(request):
    if request.user.is_authenticated:
        return redirect('lista_usuarios')
    msg = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('lista_usuarios')
        else:
            msg = 'Usuario o contraseña incorrectos'
    return render(request, 'usuarios/login.html', {'msg': msg})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def lista_usuarios(request):
    usuarios = User.objects.all()
    return render(request, 'usuarios/lista.html', {'usuarios': usuarios})

@login_required
def crear_usuario(request):
    if request.method == 'POST':
        form = CrearUsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_usuarios')
    else:
        form = CrearUsuarioForm()
    return render(request, 'usuarios/crear.html', {'form': form})

@login_required
@require_POST
def eliminar_usuario(request, user_id):
    # evita que un usuario se borre a sí mismo si quieres:
    user = get_object_or_404(User, pk=user_id)
    if request.user == user:
        # opcional: no permitir eliminarte a ti mismo
        return redirect('lista_usuarios')
    user.delete()
    return redirect('lista_usuarios')
