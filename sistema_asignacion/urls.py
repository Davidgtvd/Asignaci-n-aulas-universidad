from django.contrib import admin
from django.urls import path

from gestion import views
from gestion.views import inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', inicio, name='inicio'),

    #PEriodos--------------------------------------------------------------------------------
    path("periodos/", views.gestionar_periodos, name="periodos"),
    path('periodos/nuevo/', views.crear_periodo, name='crear_periodo'),
    path('periodos/editar/<int:pk>/', views.editar_periodo, name='editar_periodo'),
    path('periodos/eliminar/<int:pk>/', views.eliminar_periodo, name='eliminar_periodo'),

    #Paralelos-------------------------------------------------------------------------------
    path("paralelos/", views.gestionar_paralelos, name="paralelos"),

    #Asignar---------------------------------------------------------------------------------
    path("asignar-aula/", views.asignar_aula, name="asignar_aula"),
]
