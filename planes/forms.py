from django import forms
from .models import PlanEstudio, Facultad, Periodo, Asignatura


class FacultadForm(forms.ModelForm):
    class Meta:
        model = Facultad
        fields = ['nombre', 'codigo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la facultad'}),
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Código de la facultad'}),
        }

class PeriodoForm(forms.ModelForm):
    class Meta:
        model = Periodo
        fields = ['nombre', 'numero', 'tipo']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej.: Semestre 1'}),
            'numero': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
        }

class AsignaturaForm(forms.ModelForm):
    class Meta:
        model = Asignatura
        fields = [
            'codigo',
            'nombre',
            'creditos',
            'horas_teoricas',
            'horas_practicas',
            'prerequisito',
            'descripcion',
        ]
        widgets = {
            'codigo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej.: INF-101'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre de la asignatura'}),
            'creditos': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'horas_teoricas': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'horas_practicas': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'prerequisito': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Opcional'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class PlanEstudioForm(forms.ModelForm):
    class Meta:
        model = PlanEstudio
        fields = [
            'facultad',
            'nombre',
            'nivel',
            'modalidad',
            'descripcion',
            'area_disciplinar',
            'duracion_anios',
            'cantidad_periodos',
            'total_asignaturas',
            'total_creditos',
            'objetivo_general',
            'perfil_ingreso',
            'perfil_egreso',
            'justificacion',
            'estado',
        ]
        widgets = {
            'facultad': forms.Select(attrs={'class': 'form-select'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del plan de estudio'}),
            'nivel': forms.Select(attrs={'class': 'form-select'}),
            'modalidad': forms.Select(attrs={'class': 'form-select'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'area_disciplinar': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej.: Informática'}),
            'duracion_anios': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'cantidad_periodos': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'total_asignaturas': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'total_creditos': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'objetivo_general': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'perfil_ingreso': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'perfil_egreso': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'justificacion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
        }

class ImportarAsignaturasCSVForm(forms.Form):
    archivo = forms.FileField(
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )