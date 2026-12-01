from rest_framework import serializers
from .models import Taller, formato_clp


class TallerSerializer(serializers.ModelSerializer):
    cupos_disponibles = serializers.ReadOnlyField()
    valor_clp = serializers.SerializerMethodField()

    class Meta:
        model = Taller
        fields = ["id", "nombre", "instructor", "lugar", "descripcion",
                  "valor", "valor_clp", "cupos", "cupos_disponibles"]

    def get_valor_clp(self, obj):
        return formato_clp(obj.valor)

    def validate_cupos(self, valor):
        if valor < 1 or valor > 200:
            raise serializers.ValidationError("Los cupos deben ser entre 1 y 200.")
        return valor