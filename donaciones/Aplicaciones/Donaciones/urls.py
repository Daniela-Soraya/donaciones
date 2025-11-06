from django.urls import path
from . import views

urlpatterns = [
    path('',views.inicio, name='inicio'),
    path('donantes/', views.listar_donantes, name='listar_donantes'),
    path('donantes/nuevo/', views.crear_donante, name='crear_donante'),
    path('donantes/crear_donante.html/', views.crear_donante, name='crear_donante'),
    path('donantes/<int:id>/editar/', views.editar_donante, name='editar_donante'),
    path('donantes/<int:id>/eliminar/', views.eliminar_donante, name='eliminar_donante'),
   
    
    # URLs para Causa
    path('causas/', views.listar_causas, name='listar_causas'),
    path('causas/crear/', views.crear_causa, name='crear_causa'),
    path('causas/editar/<int:id>/', views.editar_causa, name='editar_causa'),
    path('causas/eliminar/<int:id>/', views.eliminar_causa, name='eliminar_causa'),
     # URLs para Donacion
    path('donaciones/', views.listar_donaciones, name='listar_donaciones'),
    path('donaciones/crear/', views.crear_donacion, name='crear_donacion'),
    path('donaciones/editar/<int:id>/', views.editar_donacion, name='editar_donacion'),
    path('donaciones/eliminar/<int:id>/', views.eliminar_donacion, name='eliminar_donacion'),
]
