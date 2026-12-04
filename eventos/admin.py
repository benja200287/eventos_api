from django.contrib import admin
from .models import Evento, Inscripcion

# Register your models here.
class inscripcionInline(admin.TabularInline):
    model = Inscripcion
    extra = 1
    readonly_fields = ("nombre", "correo", "cantidad", "creada")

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
    list_display = ("nombre", "correo", "cantidad", "evento", "creada")
    list_filter = ("evento",)
    search_fields = ("nombre", "correo", "evento__nombre")
