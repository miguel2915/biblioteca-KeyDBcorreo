
import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    # Configuración de Flask
    SECRET_KEY = os.getenv("SECRET_KEY")

    if not SECRET_KEY:
        raise RuntimeError(
            "No se encontró SECRET_KEY en el archivo .env"
        )

    DEBUG = False

    # Configuración de KeyDB
    KEYDB_HOST = os.getenv("KEYDB_HOST", "localhost")
    KEYDB_PORT = int(os.getenv("KEYDB_PORT", 6379))
    KEYDB_PASSWORD = os.getenv("KEYDB_PASSWORD") or None
    KEYDB_DB = int(os.getenv("KEYDB_DB", 0))

    # Límite de archivos
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024

    # Configuración de Gmail
    MAIL_SERVER = os.getenv("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))
    MAIL_USE_TLS = os.getenv("MAIL_USE_TLS", "True").lower() == "true"
    MAIL_USE_SSL = os.getenv("MAIL_USE_SSL", "False").lower() == "true"

    MAIL_USERNAME = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")

    MAIL_DEFAULT_SENDER = os.getenv(
        "MAIL_DEFAULT_SENDER",
        MAIL_USERNAME
    )

    MAIL_RECIPIENT = os.getenv("MAIL_RECIPIENT")

    # Configuración de Celery
    CELERY_BROKER_URL = os.getenv(
        "CELERY_BROKER_URL",
        "redis://localhost:6379/1"
    )

    CELERY_RESULT_BACKEND = os.getenv(
        "CELERY_RESULT_BACKEND",
        "redis://localhost:6379/2"
    )

    CELERY_TASK_SERIALIZER = "json"
    CELERY_ACCEPT_CONTENT = ["json"]
    CELERY_RESULT_SERIALIZER = "json"

    CELERY_TIMEZONE = "America/Panama"
    CELERY_ENABLE_UTC = True
