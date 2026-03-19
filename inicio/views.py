#inicio/views 
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def inicio(request):
    return HttpResponse("Saludos, mi nombre es Arturo Cruz Ventura")

def gato(request):
    return HttpResponse("Miau, soy un gato!")

def perro(request):
    return HttpResponse("Gua, soy un perro!")


