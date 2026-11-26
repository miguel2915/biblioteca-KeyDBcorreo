
import logging
import smtplib

from flask import Flask
from flask_mail import Mail, Message

from celery_app import celery, configurar_celery
from config import Config


# CONFIGURAR REGISTRO DE EVENTOS
logger = logging.getLogger(__name__)


# CREAR APLICACION FLASK PARA LAS TAREAS
app = Flask(__name__)
app.config.from_object(Config)


# CONFIGURAR FLASK-MAIL
mail = Mail(app)


# INTEGRAR CELERY CON FLASK
configurar_celery(app)


# TAREA ASINCRONA PARA ENVIAR CORREOS
@celery.task(
    bind=True,
    name="tasks.enviar_correo_libro",
    max_retries=3,
    default_retry_delay=30,
    autoretry_for=(
        smtplib.SMTPException,
        OSError
    ),
    retry_backoff=True,
    retry_backoff_max=300,
    retry_jitter=True
)
def enviar_correo_libro(self, accion, titulo):

    destinatario = app.config.get("MAIL_RECIPIENT")

    if not destinatario:
        raise ValueError(
            "No se ha configurado MAIL_RECIPIENT."
        )

    if accion == "agregado":

        asunto = "Libro agregado a tu biblioteca"

        contenido = (
            f"Hola,\n\n"
            f"El libro '{titulo}' ha sido agregado "
            f"correctamente a tu biblioteca personal.\n\n"
            f"¡Disfruta de tu lectura!"
        )

    elif accion == "eliminado":

        asunto = "Libro eliminado de tu biblioteca"

        contenido = (
            f"Hola,\n\n"
            f"El libro '{titulo}' ha sido eliminado "
            f"de tu biblioteca personal.\n\n"
            f"¡Gracias por utilizar nuestra aplicación!"
        )

    else:

        raise ValueError(
            "Acción de correo no válida."
        )

    mensaje = Message(
        subject=asunto,
        recipients=[destinatario],
        body=contenido
    )

    try:

        mail.send(mensaje)

        logger.info(
            "Correo enviado correctamente: %s - %s",
            accion,
            titulo
        )

        return True

    except (smtplib.SMTPException, OSError):

        logger.exception(
            "Error al enviar correo. Intento %s de %s.",
            self.request.retries + 1,
            self.max_retries + 1
        )

        raise
