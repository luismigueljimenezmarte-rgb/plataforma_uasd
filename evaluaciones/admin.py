from django.contrib import admin
from .models import Evaluacion


@admin.register(Evaluacion)
class EvaluacionAdmin(admin.ModelAdmin):
    list_display = ('plan', 'evaluador', 'decision', 'fecha')
    list_filter = ('decision', 'fecha')
    search_fields = ('plan__nombre', 'observaciones')