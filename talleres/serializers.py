from rest_framework import serializers
from .models import Taller, Reserva, formato_clp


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


class ReservaSerializer(serializers.ModelSerializer):
    taller = serializers.PrimaryKeyRelatedField(
        queryset=Taller.objects.filter(activo=True)
    )
    taller_nombre = serializers.ReadOnlyField(source="taller.nombre")
    usuario = serializers.ReadOnlyField(source="usuario.username")

    class Meta:
        model = Reserva
        fields = ["id", "usuario", "taller", "taller_nombre",
                  "cantidad", "creada"]

    def validate_cantidad(self, valor):
        if valor < 1 or valor > 4:
            raise serializers.ValidationError("Debe ser entre 1 y 4 cupos.")
        return valor

    def validate(self, datos):
        cantidad = datos.get("cantidad", 1)
        if cantidad > datos["taller"].cupos_disponibles():
            raise serializers.ValidationError(
                "No quedan cupos suficientes para este taller."
            )
        return datos