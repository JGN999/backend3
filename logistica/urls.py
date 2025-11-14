from django.contrib import admin
from django.urls import path, include

# JWT
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Swagger
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

schema_view = get_schema_view(
    openapi.Info(
        title="API Logística Global",
        default_version='v1',
        description="Documentación Swagger",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Incluimos TODO lo del app (API y HTML) desde transporte/urls.py
    path('', include('transporte.urls')),

    # JWT
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),

    # Swagger
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0)),
]
