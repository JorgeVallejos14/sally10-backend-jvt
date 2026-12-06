from django.conf import settings
from django.db import models

# Create your models here.
def formato_clp(valor):
    return f"${valor:,}".replace(",", ".")


class Taller(models.Model):
    nombre = models.CharField(max_length=120)
    instructor = models.CharField(max_length=80)
    lugar = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True)
    valor = models.PositiveIntegerField(help_text="Cuota del taller en pesos")
    cupos = models.PositiveIntegerField()
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

    def cupos_disponibles(self):
        ocupados = sum(r.cantidad for r in self.reservas.all())
        return self.cupos - ocupados


class Reserva(models.Model):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="reservas",
    )
    taller = models.ForeignKey(
        Taller,
        on_delete=models.CASCADE,
        related_name="reservas",
    )
    cantidad = models.PositiveIntegerField(default=1)
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creada"]

    def __str__(self):
        return f"{self.usuario} en {self.taller}"