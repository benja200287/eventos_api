from rest_framework import filters, mixins, viewsets
from .models import Evento, Inscripcion
from .serializers import EventoSerializer, InscripcionSerializer

class EventoViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = Evento.objects.filter(activo=True)
    serializer_class = EventoSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nombre', 'lugar']

class InscripcionViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
    
    serializer_class = InscripcionSerializer

    def get_queryset(self):
        qs = Inscripcion.objects.all()
        evento_id = self.request.query_params.get('evento')
        if evento_id:
            qs = qs.filter(evento_id=evento_id)
        return qs

