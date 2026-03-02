from datetime import date
from django.http import JsonResponse
from django.db.models import Count, Sum, F
from django.shortcuts import render, redirect
from django.contrib import messages

from rest_framework import generics, filters
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from django_filters.rest_framework import DjangoFilterBackend

from .models import Plato, Orden
from .serializers import PlatoSerializer


# =========================
# a) CONSULTAS ORM
# =========================

def platos_disponibles(request):
    platos = Plato.objects.filter(disponible=True).order_by('precio')
    data = list(platos.values())
    return JsonResponse(data, safe=False)


def ordenes_hoy(request):
    hoy = date.today()
    ordenes = Orden.objects.filter(fecha__date=hoy)
    data = list(ordenes.values())
    return JsonResponse(data, safe=False)


def platos_mas_vendidos(request):
    platos = Plato.objects.annotate(
        total_vendidos=Count('orden')
    ).order_by('-total_vendidos')[:4]

    data = list(platos.values('nombre', 'total_vendidos'))
    return JsonResponse(data, safe=False)


def aumentar_precio(request):
    Plato.objects.update(precio=F('precio') + 2)
    return JsonResponse({'mensaje': 'Precios actualizados'})


# =========================
# b) VISTAS API PROTEGIDAS
# =========================

class PlatoListCreateView(generics.ListCreateAPIView):
    queryset = Plato.objects.all()
    serializer_class = PlatoSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    # Filtros
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]

    # Buscar por texto
    search_fields = ['nombre', 'categoria']

    # Filtros exactos y rangos
    filterset_fields = {
        'categoria': ['exact'],
        'precio': ['gte', 'lte'],
    }

class PlatoDeleteView(generics.DestroyAPIView):
    queryset = Plato.objects.all()
    serializer_class = PlatoSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]


# =========================
# f) ENDPOINT PERSONALIZADO
# =========================

@api_view(['GET'])
def resumen_diario(request):
    hoy = date.today()
    ordenes = Orden.objects.filter(fecha__date=hoy)

    total_ordenes = ordenes.count()
    total_monto = ordenes.aggregate(Sum('total'))['total__sum'] or 0

    plato_mas_vendido = Plato.objects.annotate(
        total=Count('orden')
    ).order_by('-total').first()

    return Response({
        "total_ordenes": total_ordenes,
        "total_monto": total_monto,
        "plato_mas_vendido": plato_mas_vendido.nombre if plato_mas_vendido else None
    })


# =========================
# VISTAS TEMPLATE (BOOTSTRAP)
# =========================

def ordenes_template(request):
    ordenes = Orden.objects.all()
    return render(request, 'ordenes_list.html', {'ordenes': ordenes})


def crear_plato_template(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        categoria = request.POST['categoria']
        precio = request.POST['precio']

        Plato.objects.create(
            nombre=nombre,
            categoria=categoria,
            precio=precio,
            disponible=True
        )

        messages.success(request, "Plato creado correctamente")
        return redirect('/ordenes/')

    return render(request, 'crear_plato.html')