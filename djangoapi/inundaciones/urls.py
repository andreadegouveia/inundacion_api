from django.urls import path, include
from . import views

urlpatterns = [
    # ==========================================
    # Rutas para tabla Refugio
    # ==========================================
    path('refugio/<str:action>/', views.Refugios.as_view(), name='refugio'), 
    path('refugio/<str:action>/<int:id>/', views.Refugios.as_view(), name='refugio'), 

    # ==========================================
    # Rutas para tabla ZonaInundable
    # ==========================================
    path('zona_inundable/<str:action>/', views.ZonaInundable.as_view(), name='zona_inundable'), 
    path('zona_inundable/<str:action>/<int:id>/', views.ZonaInundable.as_view(), name='zona_inundable'), 

    # ==========================================
    # Rutas para tabla RutaEvacuacion
    # ==========================================
    path('ruta_evaluacion/<str:action>/', views.RutaEvacuacion.as_view(), name='ruta_evacuacion'), 
    path('ruta_evaluacion/<str:action>/<int:id>/', views.RutaEvacuacion.as_view(), name='ruta_evacuacion') 
]