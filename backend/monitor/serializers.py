from rest_framework import serializers
from .models import User, MonitorTarget, IncidentLog

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'first_name', 'last_name', 'email', 'role')

class MonitorTargetSerializer(serializers.ModelSerializer):
    class Meta:
        model = MonitorTarget
        fields = ('id', 'name', 'url', 'is_active', 'created_at')

class IncidentLogSerializer(serializers.ModelSerializer):
    target = MonitorTargetSerializer(read_only=True)

    class Meta:
        model = IncidentLog
        fields = ('id', 'target', 'status_code', 'error_message', 'status', 'timestamp', 'resolved_at')
