from django import forms
from .models import PeriodoAcademico, Asignacion, Paralelo


class PeriodoAcademicoForm(forms.ModelForm):
    class Meta:
        model = PeriodoAcademico
        fields = ['facultad', 'nombre', 'fecha_inicio', 'fecha_fin']
        widgets = {
            'fecha_inicio': forms.DateInput(attrs={'type': 'date'}),
            'fecha_fin': forms.DateInput(attrs={'type': 'date'}),
        }

class AsignacionForm(forms.ModelForm):
    class Meta:
        model = Asignacion
        fields = ['aula', 'paralelo', 'horario']

class ParaleloForm(forms.ModelForm):
    class Meta:
        model = Paralelo
        fields = ['ciclo', 'periodo', 'letra']