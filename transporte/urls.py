# logistica/transporte/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VehiculoViewSet, AeronaveViewSet, ConductorViewSet, PilotoViewSet,
    RutaViewSet, ClienteViewSet, CargaViewSet, DespachoViewSet,
    lista_despachos, crear_despacho, detalle_despacho, editar_despacho, eliminar_despacho
)

router = DefaultRouter()
router.register(r"vehiculos", VehiculoViewSet)
router.register(r"aeronaves", AeronaveViewSet)
router.register(r"conductores", ConductorViewSet)
router.register(r"pilotos", PilotoViewSet)
router.register(r"rutas", RutaViewSet)
router.register(r"clientes", ClienteViewSet)
router.register(r"cargas", CargaViewSet)
router.register(r"despachos", DespachoViewSet)

urlpatterns = [
    # API bajo /api/
    path("api/", include(router.urls)),

    # HTML
    path("despachos-web/", lista_despachos, name="lista_despachos"),
    path("despachos-web/crear/", crear_despacho, name="crear_despacho"),
    path("despachos-web/<int:pk>/", detalle_despacho, name="detalle_despacho"),
    path("despachos-web/<int:pk>/editar/", editar_despacho, name="editar_despacho"),
    path("despachos-web/<int:pk>/eliminar/", eliminar_despacho, name="eliminar_despacho"),
]
