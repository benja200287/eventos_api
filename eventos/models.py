from django.conf import settings
from django.db import models

# Create your models here.
class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha = models.DateTimeField()
    lugar = models.CharField(max_length=100)
    valor = models.PositiveIntegerField(help_text="Ingrese el valor de la entrada")
    cupos = models.PositiveIntegerField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

    def cupos_disponibles(self):
        ocupados = sum(i.cantidad for i in self.inscripciones.all())
        return self.cupos - ocupados

class Inscripcion(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='inscripciones')
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='inscripciones')
    cantidad = models.PositiveIntegerField(default=1)
    creada = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario} en {self.evento.nombre}"
    


    