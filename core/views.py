from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from planes.models import PlanEstudio
from .forms import LoginForm


class CustomLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('inicio')


@login_required
def inicio(request):
    total_planes = PlanEstudio.objects.count()
    borradores = PlanEstudio.objects.filter(estado='borrador').count()
    sometidos = PlanEstudio.objects.filter(estado='sometido').count()
    en_revision = PlanEstudio.objects.filter(estado='en_revision').count()
    aprobados = PlanEstudio.objects.filter(estado='aprobado').count()
    rechazados = PlanEstudio.objects.filter(estado='rechazado').count()
    ultimos_planes = PlanEstudio.objects.select_related('facultad').order_by('-fecha_creacion')[:5]

    context = {
        'total_planes': total_planes,
        'borradores': borradores,
        'sometidos': sometidos,
        'en_revision': en_revision,
        'aprobados': aprobados,
        'rechazados': rechazados,
        'ultimos_planes': ultimos_planes,
    }
    return render(request, 'core/inicio.html', context)