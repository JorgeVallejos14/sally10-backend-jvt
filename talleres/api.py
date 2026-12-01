from rest_framework import mixins, viewsets
from .models import Taller, Reserva
from .serializers import TallerSerializer, ReservaSerializer


class TallerViewSet(mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    viewsets.GenericViewSet):
    queryset = Taller.objects.filter(activo=True)
    serializer_class = TallerSerializer


class ReservaViewSet(mixins.ListModelMixin,
                     mixins.CreateModelMixin,
                     viewsets.GenericViewSet):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer