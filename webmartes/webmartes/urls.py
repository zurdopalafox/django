"""
URL configuration for webmartes project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# Rutas para mi servidor https://carlitos
from django.urls import path, include
# Creamos Metodos que tenemos en views
from practica import views
# Creamos las rutas
urlpatterns = [
# Desde el navegador teclear : http://127.0.0.1:8000/practica
    path('practica', views.index, name="practica.urls"),         #'' significa que no se pone nada
# Desde el navegador teclear : http://127.0.0.1:8000/practica/otraurl/
    path('practica/otraurl/', views.otraurl, name="otraurl"),
]