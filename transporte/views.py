from django.shortcuts import render, redirect
from django.forms import ModelForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.forms import ModelForm

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages


from rest_framework.viewsets import ModelViewSet
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

from .filters import DespachoFilter
from .models import Vehiculo, Aeronave, Conductor, Piloto, Ruta, Cliente, Carga, Despacho
from .serializers import (
    VehiculoSerializer, AeronaveSerializer, ConductorSerializer, PilotoSerializer,
    RutaSerializer, ClienteSerializer, CargaSerializer, DespachoSerializer
)

# ====== API CRUD ======

class VehiculoViewSet(ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["patente", "tipo"]
    ordering_fields = ["capacidad", "patente"]

class AeronaveViewSet(ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["matricula", "tipo"]
    ordering_fields = ["capacidad", "matricula"]

class ConductorViewSet(ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre", "licencia"]
    ordering_fields = ["nombre"]

class PilotoViewSet(ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre", "licencia"]
    ordering_fields = ["nombre"]

class RutaViewSet(ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["origen", "destino"]
    ordering_fields = ["id"]

class ClienteViewSet(ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["nombre", "rut"]
    ordering_fields = ["nombre"]

class CargaViewSet(ModelViewSet):
    queryset = Carga.objects.all()
    serializer_class = CargaSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["descripcion", "tipo"]
    ordering_fields = ["peso", "volumen", "id"]

class DespachoViewSet(ModelViewSet):
    queryset = Despacho.objects.select_related(
        "vehiculo", "aeronave", "conductor", "piloto", "ruta", "carga"
    ).all()
    serializer_class = DespachoSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = DespachoFilter  # incluye rango de fechas y campos exactos
    search_fields = [
        "estado",
        "vehiculo__patente",
        "aeronave__matricula",
        "conductor__nombre",
        "piloto__nombre",
        "ruta__origen",
        "ruta__destino",
        "carga__descripcion",
    ]
    ordering_fields = ["id", "estado"]
    ordering = ["-id"]

# ====== Vistas HTML simples ======

class DespachoForm(ModelForm):
    class Meta:
        model = Despacho
        fields = ["vehiculo", "aeronave", "conductor", "piloto", "ruta", "carga", "estado", "fecha"]

def lista_despachos(request):
    qs = Despacho.objects.select_related("vehiculo","aeronave","conductor","piloto","ruta","carga").all().order_by("-id")
    estado = request.GET.get("estado")
    if estado:
        qs = qs.filter(estado=estado)
    fecha_after = request.GET.get("fecha_after")
    fecha_before = request.GET.get("fecha_before")
    if fecha_after:
        qs = qs.filter(fecha__gte=fecha_after)
    if fecha_before:
        qs = qs.filter(fecha__lte=fecha_before)
    return render(request, "transporte/despachos_list.html", {"despachos": qs})

def crear_despacho(request):
    form = DespachoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Despacho creado con éxito.")
        return redirect("lista_despachos")
    return render(request, "transporte/despachos_form.html", {"form": form})


def eliminar_despacho(request, pk):
    d = get_object_or_404(Despacho, pk=pk)
    if request.method == "POST":
        d.delete()
        messages.success(request, "Despacho eliminado.")
        return redirect("lista_despachos")
    return render(request, "transporte/despachos_confirm_delete.html", {"d": d})

def detalle_despacho(request, pk):
    d = get_object_or_404(Despacho, pk=pk)
    return render(request, "transporte/despachos_detail.html", {"d": d})

def editar_despacho(request, pk):
    d = get_object_or_404(Despacho, pk=pk)
    form = DespachoForm(request.POST or None, instance=d)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Despacho #{d.id} actualizado.")
        return redirect("lista_despachos")
    return render(request, "transporte/despachos_edit.html", {"form": form, "d": d})

def eliminar_despacho(request, pk):
    d = get_object_or_404(Despacho, pk=pk)
    if request.method == "POST":
        d.delete()
        messages.success(request, "Despacho eliminado.")
        return redirect("lista_despachos")
    return render(request, "transporte/despachos_confirm_delete.html", {"d": d})
