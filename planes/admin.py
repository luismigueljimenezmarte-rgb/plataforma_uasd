from django.contrib import admin
from .models import Facultad, PlanEstudio, Periodo, Asignatura


@admin.register(Facultad)
class FacultadAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'codigo')
    search_fields = ('nombre', 'codigo')


@admin.register(PlanEstudio)
class PlanEstudioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'facultad', 'nivel', 'modalidad', 'estado', 'fecha_creacion')
    list_filter = ('estado', 'nivel', 'modalidad', 'facultad')
    search_fields = ('nombre', 'descripcion')


@admin.register(Periodo)
class PeriodoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'plan', 'numero', 'tipo')
    list_filter = ('tipo', 'plan')
    search_fields = ('nombre', 'plan__nombre')

@admin.register(Asignatura)
class AsignaturaAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'periodo', 'creditos', 'horas_teoricas', 'horas_practicas')
    list_filter = ('periodo',)
    search_fields = ('codigo', 'nombre')