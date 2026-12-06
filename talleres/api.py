from rest_framework import mixins, permissions, viewsets
from .models import Taller, Reserva
from .serializers import TallerSerializer, ReservaSerializer


class TallerViewSet(mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    viewsets.GenericViewSet):
    queryset = Taller.objects.filter(activo=True)
    serializer_class = TallerSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ReservaViewSet(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     viewsets.GenericViewSet):
    serializer_class = ReservaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Reserva.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)