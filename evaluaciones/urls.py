from django.urls import path
from .views import crear_evaluacion

urlpatterns = [
    path('crear/<int:plan_id>/', crear_evaluacion, name='crear_evaluacion'),
]