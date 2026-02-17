from django.urls import path
from practica import views

urlpatterns = [
# Desde el navegador teclear : http://127.0.0.1:8000/practica
    path('', views.index, name="index"),         #'' significa que no se pone nada
# Desde el navegador teclear : http://127.0.0.1:8000/practica/otraurl/
    path('otraurl/', views.otraurl, name="otraurl"),
]