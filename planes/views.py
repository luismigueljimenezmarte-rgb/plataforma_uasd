from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import PlanEstudio, Facultad, Periodo, Asignatura
from .forms import PlanEstudioForm, FacultadForm, PeriodoForm, AsignaturaForm, ImportarAsignaturasCSVForm
import csv
import io

@login_required
def lista_planes(request):
    planes = PlanEstudio.objects.select_related('facultad').order_by('-fecha_creacion')
    return render(request, 'planes/lista_planes.html', {'planes': planes})


@login_required
def crear_plan(request):
    if request.method == 'POST':
        form = PlanEstudioForm(request.POST)
        if form.is_valid():
            plan = form.save(commit=False)
            if request.user.is_authenticated:
                plan.creado_por = request.user
            plan.save()
            messages.success(request, 'El plan de estudio fue registrado correctamente.')
            return redirect('lista_planes')
    else:
        form = PlanEstudioForm()

    return render(request, 'planes/crear_plan.html', {'form': form})


@login_required
def detalle_plan(request, plan_id):
    plan = get_object_or_404(PlanEstudio, id=plan_id)
    evaluaciones = plan.evaluaciones.all().order_by('-fecha')
    return render(request, 'planes/detalle_plan.html', {
        'plan': plan,
        'evaluaciones': evaluaciones,
    })


@login_required
def editar_plan(request, plan_id):
    plan = get_object_or_404(PlanEstudio, id=plan_id)

    if request.method == 'POST':
        form = PlanEstudioForm(request.POST, instance=plan)
        if form.is_valid():
            form.save()
            messages.success(request, 'El plan de estudio fue actualizado correctamente.')
            return redirect('detalle_plan', plan_id=plan.id)
    else:
        form = PlanEstudioForm(instance=plan)

    return render(request, 'planes/editar_plan.html', {
        'form': form,
        'plan': plan,
    })


@login_required
def eliminar_plan(request, plan_id):
    plan = get_object_or_404(PlanEstudio, id=plan_id)

    if request.method == 'POST':
        plan.delete()
        messages.success(request, 'El plan de estudio fue eliminado correctamente.')
        return redirect('lista_planes')

    return render(request, 'planes/eliminar_plan.html', {'plan': plan})


@login_required
def lista_facultades(request):
    facultades = Facultad.objects.all().order_by('nombre')
    return render(request, 'planes/lista_facultades.html', {'facultades': facultades})


@login_required
def crear_facultad(request):
    if request.method == 'POST':
        form = FacultadForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'La facultad fue registrada correctamente.')
            return redirect('lista_facultades')
    else:
        form = FacultadForm()

    return render(request, 'planes/crear_facultad.html', {'form': form})


@login_required
def editar_facultad(request, facultad_id):
    facultad = get_object_or_404(Facultad, id=facultad_id)

    if request.method == 'POST':
        form = FacultadForm(request.POST, instance=facultad)
        if form.is_valid():
            form.save()
            messages.success(request, 'La facultad fue actualizada correctamente.')
            return redirect('lista_facultades')
    else:
        form = FacultadForm(instance=facultad)

    return render(request, 'planes/editar_facultad.html', {
        'form': form,
        'facultad': facultad,
    })


@login_required
def eliminar_facultad(request, facultad_id):
    facultad = get_object_or_404(Facultad, id=facultad_id)

    if request.method == 'POST':
        facultad.delete()
        messages.success(request, 'La facultad fue eliminada correctamente.')
        return redirect('lista_facultades')

    return render(request, 'planes/eliminar_facultad.html', {
        'facultad': facultad,
    })

@login_required
def lista_periodos(request, plan_id):
    plan = get_object_or_404(PlanEstudio, id=plan_id)
    periodos = plan.periodos.all()
    return render(request, 'planes/lista_periodos.html', {
        'plan': plan,
        'periodos': periodos,
    })


@login_required
def crear_periodo(request, plan_id):
    plan = get_object_or_404(PlanEstudio, id=plan_id)

    if request.method == 'POST':
        form = PeriodoForm(request.POST)
        if form.is_valid():
            periodo = form.save(commit=False)
            periodo.plan = plan
            periodo.save()
            messages.success(request, 'El período fue registrado correctamente.')
            return redirect('lista_periodos', plan_id=plan.id)
    else:
        form = PeriodoForm()

    return render(request, 'planes/crear_periodo.html', {
        'form': form,
        'plan': plan,
    })


@login_required
def editar_periodo(request, periodo_id):
    periodo = get_object_or_404(Periodo, id=periodo_id)

    if request.method == 'POST':
        form = PeriodoForm(request.POST, instance=periodo)
        if form.is_valid():
            form.save()
            messages.success(request, 'El período fue actualizado correctamente.')
            return redirect('lista_periodos', plan_id=periodo.plan.id)
    else:
        form = PeriodoForm(instance=periodo)

    return render(request, 'planes/editar_periodo.html', {
        'form': form,
        'periodo': periodo,
    })


@login_required
def eliminar_periodo(request, periodo_id):
    periodo = get_object_or_404(Periodo, id=periodo_id)
    plan_id = periodo.plan.id

    if request.method == 'POST':
        periodo.delete()
        messages.success(request, 'El período fue eliminado correctamente.')
        return redirect('lista_periodos', plan_id=plan_id)

    return render(request, 'planes/eliminar_periodo.html', {
        'periodo': periodo,
    })

@login_required
def lista_asignaturas(request, periodo_id):
    periodo = get_object_or_404(Periodo, id=periodo_id)
    asignaturas = periodo.asignaturas.all()
    return render(request, 'planes/lista_asignaturas.html', {
        'periodo': periodo,
        'asignaturas': asignaturas,
    })


@login_required
def crear_asignatura(request, periodo_id):
    periodo = get_object_or_404(Periodo, id=periodo_id)

    if request.method == 'POST':
        form = AsignaturaForm(request.POST)
        if form.is_valid():
            asignatura = form.save(commit=False)
            asignatura.periodo = periodo
            asignatura.save()
            messages.success(request, 'La asignatura fue registrada correctamente.')
            return redirect('lista_asignaturas', periodo_id=periodo.id)
    else:
        form = AsignaturaForm()

    return render(request, 'planes/crear_asignatura.html', {
        'form': form,
        'periodo': periodo,
    })


@login_required
def editar_asignatura(request, asignatura_id):
    asignatura = get_object_or_404(Asignatura, id=asignatura_id)

    if request.method == 'POST':
        form = AsignaturaForm(request.POST, instance=asignatura)
        if form.is_valid():
            form.save()
            messages.success(request, 'La asignatura fue actualizada correctamente.')
            return redirect('lista_asignaturas', periodo_id=asignatura.periodo.id)
    else:
        form = AsignaturaForm(instance=asignatura)

    return render(request, 'planes/editar_asignatura.html', {
        'form': form,
        'asignatura': asignatura,
    })


@login_required
def eliminar_asignatura(request, asignatura_id):
    asignatura = get_object_or_404(Asignatura, id=asignatura_id)
    periodo_id = asignatura.periodo.id

    if request.method == 'POST':
        asignatura.delete()
        messages.success(request, 'La asignatura fue eliminada correctamente.')
        return redirect('lista_asignaturas', periodo_id=periodo_id)

    return render(request, 'planes/eliminar_asignatura.html', {
        'asignatura': asignatura,
    })

@login_required
def importar_asignaturas_csv(request, periodo_id):
    periodo = get_object_or_404(Periodo, id=periodo_id)

    if request.method == 'POST':
        form = ImportarAsignaturasCSVForm(request.POST, request.FILES)
        if form.is_valid():
            archivo = request.FILES['archivo']

            if not archivo.name.endswith('.csv'):
                messages.error(request, 'Debes subir un archivo CSV.')
                return redirect('importar_asignaturas_csv', periodo_id=periodo.id)

            try:
                contenido = archivo.read().decode('utf-8')
                lector = csv.DictReader(io.StringIO(contenido))

                cantidad = 0

                for fila in lector:
                    codigo = (fila.get('codigo') or '').strip()
                    nombre = (fila.get('nombre') or '').strip()

                    if not codigo or not nombre:
                        continue

                    creditos = int((fila.get('creditos') or 0))
                    horas_teoricas = int((fila.get('horas_teoricas') or 0))
                    horas_practicas = int((fila.get('horas_practicas') or 0))
                    prerequisito = (fila.get('prerequisito') or '').strip()
                    descripcion = (fila.get('descripcion') or '').strip()

                    Asignatura.objects.create(
                        periodo=periodo,
                        codigo=codigo,
                        nombre=nombre,
                        creditos=creditos,
                        horas_teoricas=horas_teoricas,
                        horas_practicas=horas_practicas,
                        prerequisito=prerequisito,
                        descripcion=descripcion,
                    )
                    cantidad += 1

                messages.success(request, f'Se importaron {cantidad} asignaturas correctamente.')
                return redirect('lista_asignaturas', periodo_id=periodo.id)

            except Exception as e:
                messages.error(request, f'Ocurrió un error al importar el archivo: {e}')
                return redirect('importar_asignaturas_csv', periodo_id=periodo.id)
    else:
        form = ImportarAsignaturasCSVForm()

    return render(request, 'planes/importar_asignaturas_csv.html', {
        'form': form,
        'periodo': periodo,
    })