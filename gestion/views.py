from django.shortcuts import render, get_object_or_404, redirect

from gestion.forms import PeriodoAcademicoForm
from gestion.models import PeriodoAcademico


def inicio(request):
    return render(request, 'gestion/index.html')

def gestionar_paralelos(request):
    return render(request, "gestion/paralelos.html")

def asignar_aula(request):
    return render(request, "gestion/asignar_aula.html")

def gestionar_periodos(request):
    periodos = PeriodoAcademico.objects.all()
    return render(request, 'gestion/periodos/lista.html', {
        'periodos': periodos
    })

#PERIODO ------------------------------------------------------
def crear_periodo(request):
    form = PeriodoAcademicoForm()
    return render(request, "gestion/periodos/form.html", {"form": form})


def editar_periodo(request, id):
    return render(request, "gestion/periodos/form.html")

def eliminar_periodo(request, id):
    return render(request, "gestion/periodos/confirmar.html")
