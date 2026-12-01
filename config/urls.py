from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from talleres.api import TallerViewSet, ReservaViewSet

router = DefaultRouter()
router.register("talleres", TallerViewSet)
router.register("reservas", ReservaViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]