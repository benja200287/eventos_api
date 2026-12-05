from django.contrib import admin
from .models import Evento, Inscripcion

# Register your models here.
class inscripcionInline(admin.TabularInline):
    model = Inscripcion
    extra = 0
    readonly_fields = ("usuario", "cantidad", "creada")

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "fecha", "lugar", "valor", "cupos", "activo")
    list_filter = ("activo",)
    search_fields = ("nombre", "descripcion", "lugar")
    list_editable = ("activo",)
    inlines = [inscripcionInline]

    @admin.display(description="Cupos disponibles")
    def cupos_disponibles(self, obj):
        return obj.cupos_disponibles()

@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ("usuario", "cantidad", "evento", "creada")
    list_filter = ("evento",)
    search_fields = ("usuario__username", "evento__nombre")
