from django.core.exceptions import ValidationError
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from gestion.forms import PeriodoAcademicoForm, AsignacionForm, ParaleloForm
from gestion.models import PeriodoAcademico, Paralelo, Asignacion, Carrera, Ciclo, EstadoAula, HorarioAcademico, Aula


def inicio(request):
    return render(request, 'gestion/index.html')

#PARALELOS---------------
# LISTAR
def gestionar_paralelos(request):
    paralelos = Paralelo.objects.select_related(
        'ciclo__carrera',
        'periodo'
    ).all()

    return render(request, 'gestion/paralelos/lista.html', {
        'paralelos': paralelos
    })


# CREAR
def crear_paralelo(request):
    if request.method == 'POST':
        form = ParaleloForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Paralelo creado correctamente.")
            return redirect('paralelos')
    else:
        form = ParaleloForm()

    return render(request, 'gestion/paralelos/form.html', {
        'form': form,
        'accion': 'Crear'
    })


# EDITAR
def editar_paralelo(request, pk):
    paralelo = get_object_or_404(Paralelo, pk=pk)

    if request.method == 'POST':
        form = ParaleloForm(request.POST, instance=paralelo)
        if form.is_valid():
            form.save()
            messages.success(request, "Paralelo actualizado correctamente.")
            return redirect('paralelos')
    else:
        form = ParaleloForm(instance=paralelo)

    return render(request, 'gestion/paralelos/form.html', {
        'form': form,
        'accion': 'Editar'
    })


# ELIMINAR
def eliminar_paralelo(request, pk):
    paralelo = get_object_or_404(Paralelo, pk=pk)
    paralelo.delete()
    messages.success(request, "Paralelo eliminado.")
    return redirect('paralelos')

#ASIGNAR--------------------------------
def asignar_aula(request):
    carreras = Carrera.objects.all()

    carrera_id = request.GET.get("carrera")
    ciclo_id = request.GET.get("ciclo")
    paralelo_id = request.GET.get("paralelo")

    ciclos = paralelos = aulas = horarios = []

    if carrera_id:
        ciclos = Ciclo.objects.filter(carrera_id=carrera_id)

    if ciclo_id:
        paralelos = Paralelo.objects.filter(ciclo_id=ciclo_id)

    if paralelo_id:
        paralelo = Paralelo.objects.get(id=paralelo_id)

        aulas = Aula.objects.filter(
            disponibilidades__periodo=paralelo.periodo,
            disponibilidades__estado=EstadoAula.DISPONIBLE
        ).distinct()

        horarios = HorarioAcademico.objects.all()

    if request.method == "POST":
        aula_id = request.POST.get("aula")
        horario_id = request.POST.get("horario")

        try:
            asignacion = Asignacion.objects.create(
                aula_id=aula_id,
                paralelo_id=paralelo_id,
                horario_id=horario_id
            )
            return redirect("asignar_aula")

        except ValidationError as e:
            error = e.message
    else:
        error = None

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
            "error": error,
        }
    )


#PERIODO ------------------------------------------------------
def gestionar_periodos(request):
    periodos = PeriodoAcademico.objects.all()
    return render(request, 'gestion/periodos/lista.html', {
        'periodos': periodos
    })

#CREAR
def crear_periodo(request):
    if request.method == 'POST':
        form = PeriodoAcademicoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Período académico creado correctamente.")
            return redirect('periodos')
    else:
        form = PeriodoAcademicoForm()

    return render(request, 'gestion/periodos/form.html', {
        'form': form,
        'accion': 'Crear'
    })


# EDITAR
def editar_periodo(request, pk):
    periodo = get_object_or_404(PeriodoAcademico, pk=pk)

    if request.method == 'POST':
        form = PeriodoAcademicoForm(request.POST, instance=periodo)
        if form.is_valid():
            form.save()
            messages.success(request, "Período académico actualizado.")
            return redirect('periodos')
    else:
        form = PeriodoAcademicoForm(instance=periodo)

    return render(request, 'gestion/periodos/form.html', {
        'form': form,
        'accion': 'Editar'
    })


# ELIMINAR
def eliminar_periodo(request, pk):
    periodo = get_object_or_404(PeriodoAcademico, pk=pk)
    periodo.delete()
    messages.success(request, "Período académico eliminado.")
    return redirect('periodos')