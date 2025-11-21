from django.urls import path
from .views import login_view, logout_view, lista_usuarios, crear_usuario, eliminar_usuario
from django.contrib.auth.decorators import login_required

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('lista/', login_required(lista_usuarios), name='lista_usuarios'),
    path('crear/', login_required(crear_usuario), name='crear_usuario'),
    path('eliminar/<int:id>/', login_required(eliminar_usuario), name='eliminar_usuario'),
]
