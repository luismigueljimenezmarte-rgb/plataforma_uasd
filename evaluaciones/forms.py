from django import forms
from .models import Evaluacion


class EvaluacionForm(forms.ModelForm):
    class Meta:
        model = Evaluacion
        fields = ['observaciones', 'decision']
        widgets = {
            'observaciones': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Escriba las observaciones de la evaluación'
            }),
            'decision': forms.Select(attrs={'class': 'form-select'}),
        }