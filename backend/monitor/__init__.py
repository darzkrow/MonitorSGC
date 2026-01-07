# Este archivo asegura que Celery se cargue cuando Django se inicie.

from project.celery import app as celery_app

__all__ = ('celery_app',)
