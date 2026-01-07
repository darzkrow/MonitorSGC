from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import User, MonitorTarget, IncidentLog
from .serializers import UserSerializer, MonitorTargetSerializer, IncidentLogSerializer
from .permissions import IsAdminOrSuperuser, IsTechnicianOrHigher, IsAnalystReadOnly

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminOrSuperuser]

class MonitorTargetViewSet(viewsets.ModelViewSet):
    queryset = MonitorTarget.objects.all()
    serializer_class = MonitorTargetSerializer
    permission_classes = [IsAdminOrSuperuser] # Solo Admins pueden crear/editar/eliminar objetivos

    def get_permissions(self):
        """
        Los analistas y técnicos pueden ver la lista de objetivos, 
        pero solo los administradores pueden modificarlos.
        """
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]
        return [IsAdminOrSuperuser()]


class IncidentLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para visualizar y gestionar incidentes.
    - ReadOnly para Analistas.
    - Técnicos pueden actualizar (marcar como resuelto).
    """
    queryset = IncidentLog.objects.all().order_by('-timestamp')
    serializer_class = IncidentLogSerializer
    permission_classes = [IsAnalystReadOnly]

    def get_permissions(self):
        if self.action == 'update' or self.action == 'partial_update':
            return [IsTechnicianOrHigher()]
        return [IsAuthenticated()]

