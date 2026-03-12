from django.db import models
from django.contrib.auth.models import User


class Facultad(models.Model):
    nombre = models.CharField(max_length=150)
    codigo = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.nombre


class PlanEstudio(models.Model):
    ESTADOS = [
        ('borrador', 'Borrador'),
        ('sometido', 'Sometido'),
        ('en_revision', 'En revisión'),
        ('aprobado', 'Aprobado'),
        ('rechazado', 'Rechazado'),
    ]

    NIVELES = [
        ('grado', 'Grado'),
        ('posgrado', 'Posgrado'),
        ('tecnico', 'Técnico'),
    ]

    MODALIDADES = [
        ('presencial', 'Presencial'),
        ('virtual', 'Virtual'),
        ('mixta', 'Mixta'),
    ]

    facultad = models.ForeignKey(Facultad, on_delete=models.CASCADE, related_name='planes')
    nombre = models.CharField(max_length=200)
    nivel = models.CharField(max_length=20, choices=NIVELES)
    modalidad = models.CharField(max_length=20, choices=MODALIDADES)
    descripcion = models.TextField()

    area_disciplinar = models.CharField(max_length=100, blank=True)
    duracion_anios = models.PositiveIntegerField(default=4)
    cantidad_periodos = models.PositiveIntegerField(default=8)
    total_asignaturas = models.PositiveIntegerField(default=0)
    total_creditos = models.PositiveIntegerField(default=0)

    objetivo_general = models.TextField(blank=True)
    perfil_ingreso = models.TextField(blank=True)
    perfil_egreso = models.TextField(blank=True)
    justificacion = models.TextField(blank=True)

    estado = models.CharField(max_length=20, choices=ESTADOS, default='borrador')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nombre
    
class Periodo(models.Model):
    TIPOS = [
        ('semestre', 'Semestre'),
        ('cuatrimestre', 'Cuatrimestre'),
        ('trimestre', 'Trimestre'),
    ]

    plan = models.ForeignKey(PlanEstudio, on_delete=models.CASCADE, related_name='periodos')
    nombre = models.CharField(max_length=100)
    numero = models.PositiveIntegerField()
    tipo = models.CharField(max_length=20, choices=TIPOS, default='semestre')

    class Meta:
        ordering = ['numero']
        unique_together = ('plan', 'numero')

    def __str__(self):
        return f"{self.nombre} - {self.plan.nombre}"
    
class Asignatura(models.Model):
    periodo = models.ForeignKey(Periodo, on_delete=models.CASCADE, related_name='asignaturas')
    codigo = models.CharField(max_length=20)
    nombre = models.CharField(max_length=150)
    creditos = models.PositiveIntegerField(default=0)
    horas_teoricas = models.PositiveIntegerField(default=0)
    horas_practicas = models.PositiveIntegerField(default=0)
    prerequisito = models.CharField(max_length=150, blank=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        ordering = ['codigo']

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"