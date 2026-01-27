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

# ===============================
# REGISTROS BÁSICOS
# ===============================

admin.site.register(Facultad)
admin.site.register(Carrera)
admin.site.register(Bloque)
admin.site.register(Piso)
admin.site.register(Aula)
admin.site.register(Ciclo)
admin.site.register(PeriodoAcademico)
admin.site.register(Paralelo)
admin.site.register(HorarioAcademico)

# ===============================
# REGISTROS MEJORADOS
# ===============================

@admin.register(DisponibilidadAula)
class DisponibilidadAulaAdmin(admin.ModelAdmin):
    list_display = ('aula', 'periodo', 'estado')
    list_filter = ('periodo', 'estado')
    search_fields = ('aula__codigo',)


@admin.register(Asignacion)
class AsignacionAdmin(admin.ModelAdmin):
    list_display = ('aula', 'paralelo', 'horario')
    list_filter = ('horario',)
    search_fields = ('aula__codigo',)
