from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
#Creamos métodos para dibujar las vistas
def index(request):
# 	return HttpResponse("Mi primera página Django Palafoxiana desde practica !!!")
    return render(request, "htmls/index.html")

def otraurl(request):
# 	return HttpResponse("Otra URL Palafoxiana desde practica !!!")
    return render(request, "htmls/prueba.html")
