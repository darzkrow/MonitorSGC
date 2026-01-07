from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, MonitorTargetViewSet, IncidentLogViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'targets', MonitorTargetViewSet)
router.register(r'incidents', IncidentLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
