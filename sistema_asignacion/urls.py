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
    path('paralelos/nuevo/', views.crear_paralelo, name='crear_paralelo'),
    path('paralelos/editar/<int:pk>/', views.editar_paralelo, name='editar_paralelo'),
    path('paralelos/eliminar/<int:pk>/', views.eliminar_paralelo, name='eliminar_paralelo'),

    #Asignar---------------------------------------------------------------------------------
    path("asignar-aula/", views.asignar_aula, name="asignar_aula"),
]
