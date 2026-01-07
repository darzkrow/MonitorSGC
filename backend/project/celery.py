# Este archivo configura la instancia de la aplicación Celery
import os
from celery import Celery

# Establecer el módulo de configuración de Django para el programa 'celery'.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')

app = Celery('project')

# Usar una cadena aquí significa que el worker no necesita serializar
# el objeto de configuración a procesos hijos.
# - namespace='CELERY' significa que todas las claves de configuración de Celery
#   deben tener un prefijo `CELERY_`.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Cargar automáticamente los módulos de tareas de todas las aplicaciones registradas.
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
