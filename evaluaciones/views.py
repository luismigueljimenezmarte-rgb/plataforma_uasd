from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import EvaluacionForm
from planes.models import PlanEstudio


@login_required
def crear_evaluacion(request, plan_id):
    plan = get_object_or_404(PlanEstudio, id=plan_id)

    if request.method == 'POST':
        form = EvaluacionForm(request.POST)
        if form.is_valid():
            evaluacion = form.save(commit=False)
            evaluacion.plan = plan

            if request.user.is_authenticated:
                evaluacion.evaluador = request.user

            evaluacion.save()

            if evaluacion.decision == 'aprobado':
                plan.estado = 'aprobado'
            elif evaluacion.decision == 'rechazado':
                plan.estado = 'rechazado'
            else:
                plan.estado = 'en_revision'

            plan.save()
            messages.success(request, 'La evaluación fue registrada correctamente.')
            return redirect('detalle_plan', plan_id=plan.id)
    else:
        form = EvaluacionForm()

    return render(request, 'evaluaciones/crear_evaluacion.html', {
        'form': form,
        'plan': plan,
    })