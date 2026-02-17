from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
#Creamos métodos para dibujar las vistas
def index(request):
 	return HttpResponse("Mi primera página Django Palafoxiana desde webproject !!!")

def otraurl(request):
 	return HttpResponse("Otra URL Palafoxiana desde webproject !!!")
