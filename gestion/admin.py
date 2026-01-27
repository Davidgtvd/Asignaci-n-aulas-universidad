from django.contrib import admin
from .models import (
    Facultad,
    Carrera,
    Bloque,
    Piso,
    Aula,
    Ciclo,
    PeriodoAcademico,
    Paralelo,
    HorarioAcademico,
    DisponibilidadAula,
    Asignacion
)

# ==================================================
# FACULTAD Y CARRERA
# ==================================================

@admin.register(Facultad)
class FacultadAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'siglas')
    search_fields = ('nombre', 'siglas')


@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'codigo', 'facultad')
    list_filter = ('facultad',)
    search_fields = ('nombre', 'codigo')


# ==================================================
# INFRAESTRUCTURA
# ==================================================

@admin.register(Bloque)
class BloqueAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'numero', 'facultad')
    list_filter = ('facultad',)
    search_fields = ('nombre',)


@admin.register(Piso)
class PisoAdmin(admin.ModelAdmin):
    list_display = ('numero', 'bloque')
    list_filter = ('bloque__facultad', 'bloque')


@admin.register(Aula)
class AulaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'capacidad', 'piso', 'get_bloque', 'get_facultad')
    list_filter = ('piso__bloque__facultad', 'piso__bloque')
    search_fields = ('codigo',)

    def get_bloque(self, obj):
        return obj.piso.bloque
    get_bloque.short_description = "Bloque"

    def get_facultad(self, obj):
        return obj.piso.bloque.facultad
    get_facultad.short_description = "Facultad"


# ==================================================
# ESTRUCTURA ACADÉMICA
# ==================================================

@admin.register(Ciclo)
class CicloAdmin(admin.ModelAdmin):
    list_display = ('numero', 'carrera', 'numero_estudiantes')
    list_filter = ('carrera__facultad', 'carrera')


@admin.register(PeriodoAcademico)
class PeriodoAcademicoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'facultad', 'fecha_inicio', 'fecha_fin')
    list_filter = ('facultad',)
    search_fields = ('nombre',)


@admin.register(Paralelo)
class ParaleloAdmin(admin.ModelAdmin):
    list_display = ('letra', 'ciclo', 'periodo')
    list_filter = ('periodo', 'ciclo__carrera')


# ==================================================
# HORARIOS
# ==================================================

@admin.register(HorarioAcademico)
class HorarioAcademicoAdmin(admin.ModelAdmin):
    list_display = ('jornada', 'hora_inicio', 'hora_fin')
    list_filter = ('jornada',)


# ==================================================
# DISPONIBILIDAD DE AULAS
# ==================================================

@admin.register(DisponibilidadAula)
class DisponibilidadAulaAdmin(admin.ModelAdmin):
    list_display = ('aula', 'periodo', 'estado')
    list_filter = ('periodo', 'estado')
    search_fields = ('aula__codigo',)


# ==================================================
# ASIGNACIÓN (LÓGICA CENTRAL)
# ==================================================

@admin.register(Asignacion)
class AsignacionAdmin(admin.ModelAdmin):
    list_display = ('aula', 'paralelo', 'horario')
    list_filter = ('horario', 'paralelo__periodo')
    search_fields = ('aula__codigo',)
