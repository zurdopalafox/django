# Rutas para mi servidor https://carlitos
from django.urls import path
# Creamos Metodos que tenemos en views
from miaplicacion import views
# Creamos las rutas
urlpatterns = [
# Desde el navegador teclear : http://127.0.0.1:8000/urldemiaplicacion
    path('', views.index, name="index"),         #'' significa que no se pone nada
# Desde el navegador teclear : http://127.0.0.1:8000/urldemiaplicacion/otraurl/
    path('otraurl/', views.otraurl, name="otraurl")
]
