from rest_framework import mixins, viewsets
from .models import Taller
from .serializers import TallerSerializer


class TallerViewSet(mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    viewsets.GenericViewSet):
    queryset = Taller.objects.filter(activo=True)
    serializer_class = TallerSerializer