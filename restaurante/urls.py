from django.urls import path
from . import views
from .views import PlatoListCreateView, PlatoDeleteView

urlpatterns = [

    # =========================
    # ORM
    # =========================
    path('platos-disponibles/', views.platos_disponibles),
    path('ordenes-hoy/', views.ordenes_hoy),
    path('platos-mas-vendidos/', views.platos_mas_vendidos),
    path('aumentar-precio/', views.aumentar_precio),

    # =========================
    # DRF
    # =========================
    path('platos/', PlatoListCreateView.as_view()),
    path('platos/<int:pk>/', PlatoDeleteView.as_view()),

    # =========================
    # Endpoint personalizado
    # =========================
    path('resumen-diario/', views.resumen_diario),

    # =========================
    # Templates Bootstrap
    # =========================
    path('ordenes/', views.ordenes_template),
    path('crear-plato/', views.crear_plato_template),
]