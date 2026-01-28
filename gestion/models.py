from django.db import models
from django.core.exceptions import ValidationError

# ==================================================
# ESTRUCTURA ORGANIZATIVA
# ==================================================

class Facultad(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Facultad")
    siglas = models.CharField(max_length=10, verbose_name="Siglas (ej: FEIRNNR)")

    def __str__(self):
        return f"{self.nombre} ({self.siglas})"

    class Meta:
        verbose_name_plural = "Facultades"


class Carrera(models.Model):
    facultad = models.ForeignKey(
        Facultad,
        on_delete=models.CASCADE,
        related_name="carreras",
        verbose_name="Facultad"
    )
    nombre = models.CharField(max_length=100, verbose_name="Nombre de la Carrera")
    codigo = models.IntegerField(unique=True, verbose_name="Código de la Carrera")

    def __str__(self):
        return self.nombre


# ==================================================
# INFRAESTRUCTURA
# ==================================================
class Bloque(models.Model):
    facultad = models.ForeignKey(
        Facultad,
        on_delete=models.CASCADE,
        related_name="bloques",
        verbose_name="Facultad"
    )
    nombre = models.CharField(max_length=50, verbose_name="Nombre del Bloque")
    numero = models.IntegerField(verbose_name="Número de Bloque")

    def __str__(self):
        return f"{self.facultad.siglas} - Bloque {self.numero}"


class Piso(models.Model):
    bloque = models.ForeignKey(
        Bloque,
        on_delete=models.CASCADE,
        related_name="pisos",
        verbose_name="Bloque"
    )
    numero = models.IntegerField(verbose_name="Número de Piso")

    def __str__(self):
        return f"{self.bloque} - Piso {self.numero}"


class Aula(models.Model):
    piso = models.ForeignKey(
        Piso,
        on_delete=models.CASCADE,
        related_name="aulas",
        verbose_name="Piso"
    )
    codigo = models.CharField(max_length=10, unique=True, verbose_name="Código de Aula")
    capacidad = models.IntegerField(verbose_name="Capacidad de Estudiantes")
    equipamiento = models.TextField(
        verbose_name="Equipamiento (Proyector, AC, etc.)",
        blank=True
    )

    def __str__(self):
        return f"Aula {self.codigo} (Cap: {self.capacidad})"


# ==================================================
# ESTRUCTURA ACADÉMICA
# ==================================================

class Ciclo(models.Model):
    carrera = models.ForeignKey(
        Carrera,
        on_delete=models.CASCADE,
        related_name="ciclos",
        verbose_name="Carrera"
    )
    numero = models.IntegerField(verbose_name="Número de Ciclo")
    numero_estudiantes = models.IntegerField(verbose_name="Cantidad de Estudiantes")

    def __str__(self):
        return f"{self.carrera} - Ciclo {self.numero}"


class PeriodoAcademico(models.Model):
    facultad = models.ForeignKey(
        Facultad,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="periodos",
        verbose_name="Facultad"
    )
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Periodo Académico")
    fecha_inicio = models.DateField(verbose_name="Fecha de Inicio")
    fecha_fin = models.DateField(verbose_name="Fecha de Fin")

    def __str__(self):
        return f"{self.nombre} - {self.facultad}"


class Paralelo(models.Model):
    ciclo = models.ForeignKey(
        Ciclo,
        on_delete=models.CASCADE,
        related_name="paralelos",
        verbose_name="Ciclo"
    )
    periodo = models.ForeignKey(
        PeriodoAcademico,
        on_delete=models.CASCADE,
        related_name="paralelos",
        verbose_name="Periodo Académico"
    )
    letra = models.CharField(max_length=1, verbose_name="Letra del Paralelo (ej: A)")

    def __str__(self):
        return f"{self.ciclo} - Paralelo {self.letra} ({self.periodo})"


# ==================================================
# HORARIOS
# ==================================================

class HorarioAcademico(models.Model):
    JORNADAS = [
        ('matutino', 'Matutino'),
        ('vespertino', 'Vespertino'),
    ]

    jornada = models.CharField(max_length=20, choices=JORNADAS, verbose_name="Jornada")
    hora_inicio = models.TimeField(verbose_name="Hora de Inicio")
    hora_fin = models.TimeField(verbose_name="Hora de Fin")

    def __str__(self):
        return f"{self.jornada}: {self.hora_inicio} - {self.hora_fin}"


# ==================================================
# DISPONIBILIDAD DE AULAS (ESTADO POR PERIODO)
# ==================================================

class EstadoAula(models.TextChoices):
    DISPONIBLE = 'disponible', 'Disponible'
    MANTENIMIENTO = 'mantenimiento', 'Mantenimiento'
    ASIGNADO = 'asignado', 'Asignado'


class DisponibilidadAula(models.Model):
    aula = models.ForeignKey(
        Aula,
        on_delete=models.CASCADE,
        related_name="disponibilidades",
        verbose_name="Aula"
    )
    periodo = models.ForeignKey(
        PeriodoAcademico,
        on_delete=models.CASCADE,
        related_name="disponibilidades",
        verbose_name="Periodo Académico"
    )
    estado = models.CharField(
        max_length=20,
        choices=EstadoAula.choices,
        default=EstadoAula.DISPONIBLE,
        verbose_name="Estado del Aula"
    )

    class Meta:
        unique_together = ('aula', 'periodo')
        verbose_name = "Disponibilidad de Aula"
        verbose_name_plural = "Disponibilidades de Aulas"

    def __str__(self):
        return f"{self.aula} - {self.periodo} ({self.estado})"


# ==================================================
# ASIGNACIÓN (LÓGICA CENTRAL)
# ==================================================

class Asignacion(models.Model):
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE, verbose_name="Aula")
    paralelo = models.ForeignKey(Paralelo, on_delete=models.CASCADE, verbose_name="Paralelo")
    horario = models.ForeignKey(HorarioAcademico, on_delete=models.CASCADE, verbose_name="Horario")

    def clean(self):
        # 1️⃣ Validar disponibilidad del aula en el período
        disponibilidad = DisponibilidadAula.objects.filter(
            aula=self.aula,
            periodo=self.paralelo.periodo
        ).first()

        if not disponibilidad:
            raise ValidationError(
                "El aula no tiene un estado definido para este período académico."
            )

        if disponibilidad.estado != EstadoAula.DISPONIBLE:
            raise ValidationError(
                "El aula no está disponible en este período académico."
            )

        # 2️⃣ Validar cruce de horario
        cruce = Asignacion.objects.filter(
            aula=self.aula,
            horario=self.horario,
            paralelo__periodo=self.paralelo.periodo
        ).exclude(id=self.id).exists()

        if cruce:
            raise ValidationError(
                "El aula ya está ocupada en este horario."
            )

        # 3️⃣ Validar capacidad
        if self.paralelo.ciclo.numero_estudiantes > self.aula.capacidad:
            raise ValidationError(
                f"Capacidad insuficiente: Aula ({self.aula.capacidad}) - "
                f"Estudiantes ({self.paralelo.ciclo.numero_estudiantes})"
            )

    def save(self, *args, **kwargs):
        # Ejecutar validaciones
        self.full_clean()
        super().save(*args, **kwargs)

        # 4️⃣ Actualizar estado del aula si ya ocupa ambas jornadas
        asignaciones = Asignacion.objects.filter(
            aula=self.aula,
            paralelo__periodo=self.paralelo.periodo
        )

        jornadas_ocupadas = {
            a.horario.jornada for a in asignaciones
        }

        if {'matutino', 'vespertino'}.issubset(jornadas_ocupadas):
            DisponibilidadAula.objects.filter(
                aula=self.aula,
                periodo=self.paralelo.periodo
            ).update(estado=EstadoAula.ASIGNADO)

    class Meta:
        verbose_name = "Asignación de Aula"
        verbose_name_plural = "Asignaciones de Aulas"
