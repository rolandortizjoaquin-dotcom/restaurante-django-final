from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from restaurante import views  # 👈 tu app real

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # =====================
    # API REST
    # =====================
    path('api/', include('restaurante.urls')),
    path('api/token/', obtain_auth_token),

    # =====================
    # Templates Bootstrap
    # =====================
    path('ordenes/', views.ordenes_template, name='ordenes'),
    path('crear-plato/', views.crear_plato_template, name='crear_plato'),
]