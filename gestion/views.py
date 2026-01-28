from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from gestion.forms import PeriodoAcademicoForm, AsignacionForm, ParaleloForm
from gestion.models import PeriodoAcademico, Paralelo, Asignacion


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
    if request.method == 'POST':
        form = AsignacionForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Aula asignada correctamente.")
                return redirect('asignar_aula')
            except Exception as e:
                messages.error(request, str(e))
    else:
        form = AsignacionForm()

    asignaciones = Asignacion.objects.select_related(
        'aula',
        'paralelo__ciclo__carrera',
        'horario'
    )

    return render(request, 'gestion/asignaciones/asignar.html', {
        'form': form,
        'asignaciones': asignaciones
    })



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