
from celery import Celery
from flask import Flask

from config import Config


# CREAR INSTANCIA DE CELERY

celery = Celery(
    "biblioteca",
    broker=Config.CELERY_BROKER_URL,
    backend=Config.CELERY_RESULT_BACKEND
)


# CONFIGURACION DE CELERY

celery.conf.update(
    task_serializer=Config.CELERY_TASK_SERIALIZER,
    accept_content=Config.CELERY_ACCEPT_CONTENT,
    result_serializer=Config.CELERY_RESULT_SERIALIZER,
    timezone=Config.CELERY_TIMEZONE,
    enable_utc=True
)


# INTEGRACION CON FLASK

def configurar_celery(app: Flask):

    class ContextTask(celery.Task):

        def __call__(self, *args, **kwargs):

            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask

    return celery
