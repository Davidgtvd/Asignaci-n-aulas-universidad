from django.contrib import admin
from django.urls import path

from gestion import views
from gestion.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),
    path("periodos/", views.gestionar_periodos, name="periodos"),
    path("periodos/crear/", views.crear_periodo, name="crear_periodo"),
    path("periodos/<int:id>/editar/", views.editar_periodo, name="editar_periodo"),
    path("periodos/<int:id>/eliminar/", views.eliminar_periodo, name="eliminar_periodo"),

    path("paralelos/", views.gestionar_paralelos, name="paralelos"),
    path("asignar-aula/", views.asignar_aula, name="asignar_aula"),
]
