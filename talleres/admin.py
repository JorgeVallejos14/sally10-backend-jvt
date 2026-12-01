from django.contrib import admin
from .models import Taller, Reserva, formato_clp

# Register your models here.
class ReservaInline(admin.TabularInline):
    model = Reserva
    extra = 0
    readonly_fields = ("nombre", "correo", "cantidad", "creada")


@admin.register(Taller)
class TallerAdmin(admin.ModelAdmin):
    list_display = ("nombre", "instructor", "lugar", "valor_clp", "cupos",
                    "disponibles", "activo")
    list_filter = ("activo", "lugar")
    search_fields = ("nombre", "instructor", "lugar")
    list_editable = ("activo",)
    inlines = [ReservaInline]

    @admin.display(description="Cuota", ordering="valor")
    def valor_clp(self, obj):
        return formato_clp(obj.valor)

    @admin.display(description="Disponibles")
    def disponibles(self, obj):
        return obj.cupos_disponibles()


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "correo", "taller", "cantidad", "creada")
    list_filter = ("taller",)
    search_fields = ("nombre", "correo", "taller__nombre")