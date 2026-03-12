from django.urls import path
from .views import (
    lista_planes,
    crear_plan,
    detalle_plan,
    editar_plan,
    eliminar_plan,
    lista_facultades,
    crear_facultad,
    editar_facultad,
    eliminar_facultad,
    lista_periodos,
    crear_periodo,
    editar_periodo,
    eliminar_periodo,
    lista_asignaturas,
    crear_asignatura,
    editar_asignatura,
    eliminar_asignatura,
    importar_asignaturas_csv,
)

urlpatterns = [
    path('', lista_planes, name='lista_planes'),
    path('crear/', crear_plan, name='crear_plan'),

    path('facultades/', lista_facultades, name='lista_facultades'),
    path('facultades/crear/', crear_facultad, name='crear_facultad'),
    path('facultades/<int:facultad_id>/editar/', editar_facultad, name='editar_facultad'),
    path('facultades/<int:facultad_id>/eliminar/', eliminar_facultad, name='eliminar_facultad'),

    path('<int:plan_id>/', detalle_plan, name='detalle_plan'),
    path('<int:plan_id>/editar/', editar_plan, name='editar_plan'),
    path('<int:plan_id>/eliminar/', eliminar_plan, name='eliminar_plan'),

    path('<int:plan_id>/periodos/', lista_periodos, name='lista_periodos'),
    path('<int:plan_id>/periodos/crear/', crear_periodo, name='crear_periodo'),
    path('periodos/<int:periodo_id>/editar/', editar_periodo, name='editar_periodo'),
    path('periodos/<int:periodo_id>/eliminar/', eliminar_periodo, name='eliminar_periodo'),

    path('periodos/<int:periodo_id>/asignaturas/', lista_asignaturas, name='lista_asignaturas'),
    path('periodos/<int:periodo_id>/asignaturas/crear/', crear_asignatura, name='crear_asignatura'),
    path('asignaturas/<int:asignatura_id>/editar/', editar_asignatura, name='editar_asignatura'),
    path('asignaturas/<int:asignatura_id>/eliminar/', eliminar_asignatura, name='eliminar_asignatura'),
    path('periodos/<int:periodo_id>/asignaturas/importar-csv/', importar_asignaturas_csv, name='importar_asignaturas_csv'),

]