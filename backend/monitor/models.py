from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """
    Modelo de usuario extendido con roles para RBAC.
    """
    class Role(models.TextChoices):
        ADMINISTRATOR = 'ADMINISTRATOR', 'Administrator'
        TECHNICIAN = 'TECHNICIAN', 'Technician'
        ANALYST = 'ANALYST', 'Analyst'

    base_role = Role.ANALYST # Rol por defecto

    role = models.CharField(max_length=50, choices=Role.choices)

    def save(self, *args, **kwargs):
        if not self.pk:
            self.role = self.base_role
        return super().save(*args, **kwargs)

class MonitorTarget(models.Model):
    """
    Define un objetivo (IP/URL) a ser monitoreado.
    """
    name = models.CharField(max_length=100)
    url = models.URLField(unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class IncidentLog(models.Model):
    """
    Registra cada incidente/falla detectado por el monitor.
    """
    class Status(models.TextChoices):
        REPORTED = 'REPORTED', 'Reported'
        RESOLVED = 'RESOLVED', 'Resolved'

    target = models.ForeignKey(MonitorTarget, on_delete=models.CASCADE, related_name='incidents')
    status_code = models.IntegerField(null=True, blank=True)
    error_message = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.REPORTED)
    timestamp = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Incident for {self.target.name} at {self.timestamp}"
