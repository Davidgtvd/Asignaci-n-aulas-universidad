from django.core.exceptions import ValidationError
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.urls import reverse
from django.db import IntegrityError

from gestion.forms import PeriodoAcademicoForm, ParaleloForm
from gestion.models import (
    PeriodoAcademico,
    Paralelo,
    Asignacion,
    Carrera,
    Ciclo,
    EstadoAula,
    HorarioAcademico,
    Aula
)


# ==================================================
# INICIO / DASHBOARD
# ==================================================
def inicio(request):
    """
    Página principal (dashboard). Muestra contadores rápidos y accesos.
    """
    # contadores para mostrar en el dashboard
    periodos_count = PeriodoAcademico.objects.count()
    paralelos_count = Paralelo.objects.count()
    asignaciones_count = Asignacion.objects.count()
    aulas_count = Aula.objects.count()

    context = {
        'periodos_count': periodos_count,
        'paralelos_count': paralelos_count,
        'asignaciones_count': asignaciones_count,
        'aulas_count': aulas_count,
    }
    return render(request, 'gestion/index.html', context)


# ==================================================
# PARALELOS
# ==================================================
def gestionar_paralelos(request):
    """
    Lista de paralelos.
    """
    paralelos = Paralelo.objects.select_related('ciclo__carrera', 'periodo').all()
    return render(request, 'gestion/paralelos/lista.html', {
        'paralelos': paralelos
    })


def crear_paralelo(request):
    """
    Crear un nuevo paralelo.
    """
    if request.method == 'POST':
        form = ParaleloForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Paralelo creado correctamente.")
            return redirect('paralelos')
        else:
            messages.error(request, "Por favor revise los errores del formulario.")
    else:
        form = ParaleloForm()

    return render(request, 'gestion/paralelos/form.html', {
        'form': form,
        'accion': 'Crear'
    })


def editar_paralelo(request, pk):
    """
    Editar un paralelo existente.
    """
    paralelo = get_object_or_404(Paralelo, pk=pk)

    if request.method == 'POST':
        form = ParaleloForm(request.POST, instance=paralelo)
        if form.is_valid():
            form.save()
            messages.success(request, "Paralelo actualizado correctamente.")
            return redirect('paralelos')
        else:
            messages.error(request, "Por favor revise los errores del formulario.")
    else:
        form = ParaleloForm(instance=paralelo)

    return render(request, 'gestion/paralelos/form.html', {
        'form': form,
        'accion': 'Editar'
    })


def eliminar_paralelo(request, pk):
    """
    Eliminar un paralelo. (Operación inmediata; si prefieres confirmación, cambia a POST con template)
    """
    paralelo = get_object_or_404(Paralelo, pk=pk)
    paralelo.delete()
    messages.success(request, "Paralelo eliminado.")
    return redirect('paralelos')


# ==================================================
# ASIGNACIÓN DE AULAS
# ==================================================
def asignar_aula(request):
    """
    Vista para asignar un aula a un paralelo en un horario.
    Soporta filtros por carrera, ciclo y paralelo vía query params.
    """
    carreras = Carrera.objects.all()

    carrera_id = request.GET.get("carrera")
    ciclo_id = request.GET.get("ciclo")
    paralelo_id = request.GET.get("paralelo")

    ciclos = []
    paralelos = []
    aulas = []
    horarios = []

    if carrera_id:
        ciclos = Ciclo.objects.filter(carrera_id=carrera_id)

    if ciclo_id:
        paralelos = Paralelo.objects.filter(ciclo_id=ciclo_id)

    if paralelo_id:
        paralelo = get_object_or_404(Paralelo, id=paralelo_id)

        aulas = Aula.objects.filter(
            disponibilidades__periodo=paralelo.periodo,
            disponibilidades__estado=EstadoAula.DISPONIBLE
        ).distinct()

        horarios = HorarioAcademico.objects.all()

    if request.method == "POST":
        aula_id = request.POST.get("aula")
        horario_id = request.POST.get("horario")

        try:
            # Intentar crear la asignación
            Asignacion.objects.create(
                aula_id=aula_id,
                paralelo_id=paralelo_id,
                horario_id=horario_id
            )
            messages.success(request, "Aula asignada correctamente.")

            # Redirigir manteniendo los selects en la querystring
            url = reverse('asignar_aula')
            qs = f'?carrera={carrera_id or ""}&ciclo={ciclo_id or ""}&paralelo={paralelo_id or ""}'
            return redirect(url + qs)

        except ValidationError as e:
            mensaje_error = " ".join(e.messages)
            messages.error(request, mensaje_error)
        except IntegrityError:
            messages.error(request, "No se pudo crear la asignación (posible conflicto).")
        except Exception as e:
            # Captura general para evitar crash en UI; registrar/mostrar mensaje simple
            messages.error(request, f"Ocurrió un error al asignar el aula: {str(e)}")

    return render(
        request,
        "gestion/asignaciones/asignar_aula.html",
        {
            "carreras": carreras,
            "ciclos": ciclos,
            "paralelos": paralelos,
            "aulas": aulas,
            "horarios": horarios,
            "seleccion": {
                "carrera": carrera_id,
                "ciclo": ciclo_id,
                "paralelo": paralelo_id,
            },
        }
    )


# ==================================================
# PERÍODOS ACADÉMICOS
# ==================================================
def gestionar_periodos(request):
    """
    Lista de períodos académicos.
    """
    periodos = PeriodoAcademico.objects.all()
    return render(request, 'gestion/periodos/lista.html', {
        'periodos': periodos
    })


def crear_periodo(request):
    """
    Crear un nuevo período académico.
    """
    if request.method == 'POST':
        form = PeriodoAcademicoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Período académico creado correctamente.")
            return redirect('periodos')
        else:
            messages.error(request, "Por favor revise los errores del formulario.")
    else:
        form = PeriodoAcademicoForm()

    return render(request, 'gestion/periodos/form.html', {
        'form': form,
        'accion': 'Crear'
    })


def editar_periodo(request, pk):
    """
    Editar un período académico existente.
    """
    periodo = get_object_or_404(PeriodoAcademico, pk=pk)

    if request.method == 'POST':
        form = PeriodoAcademicoForm(request.POST, instance=periodo)
        if form.is_valid():
            form.save()
            messages.success(request, "Período académico actualizado.")
            return redirect('periodos')
        else:
            messages.error(request, "Por favor revise los errores del formulario.")
    else:
        form = PeriodoAcademicoForm(instance=periodo)

    return render(request, 'gestion/periodos/form.html', {
        'form': form,
        'accion': 'Editar'
    })


def eliminar_periodo(request, pk):
    """
    Eliminar un período académico.
    """
    periodo = get_object_or_404(PeriodoAcademico, pk=pk)
    periodo.delete()
    messages.success(request, "Período académico eliminado.")
    return redirect('periodos')