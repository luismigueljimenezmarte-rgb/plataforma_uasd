from django.db import models
from django.contrib.auth.models import User
from planes.models import PlanEstudio


class Evaluacion(models.Model):
    DECISIONES = [
        ('pendiente', 'Pendiente'),
        ('aprobado', 'Aprobado'),
        ('rechazado', 'Rechazado'),
    ]

    plan = models.ForeignKey(PlanEstudio, on_delete=models.CASCADE, related_name='evaluaciones')
    evaluador = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    observaciones = models.TextField()
    decision = models.CharField(max_length=20, choices=DECISIONES, default='pendiente')
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Evaluación de {self.plan.nombre}"