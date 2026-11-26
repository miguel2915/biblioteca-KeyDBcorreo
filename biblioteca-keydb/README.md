# Biblioteca Personal con KeyDB

## Descripción

Biblioteca Personal es una aplicación web desarrollada en Python utilizando Flask y KeyDB. Permite administrar una colección personal de libros mediante una interfaz gráfica sencilla e intuitiva.

Los registros se almacenan en KeyDB en formato JSON, mientras que las imágenes de portada se guardan localmente en el servidor.

La aplicación utiliza Celery para ejecutar tareas asíncronas, como el envío de correos electrónicos mediante Gmail. Los resultados de las tareas se almacenan en KeyDB y pueden consultarse mediante un módulo de monitoreo.

## Funcionalidades

- Registrar libros.
- Visualizar la colección de libros.
- Buscar libros por título, autor o género.
- Editar la información de los libros.
- Eliminar libros.
- Asignar y cambiar imágenes de portada.
- Seleccionar el estado de lectura.
- Validar campos obligatorios.
- Evitar registros duplicados por título y autor.
- Enviar notificaciones por correo electrónico al agregar o eliminar libros.
- Ejecutar tareas de correo de manera asíncrona mediante Celery.
- Reintentar automáticamente el envío de correos cuando ocurre un error temporal.
- Consultar el estado y resultado de las tareas mediante su identificador.

## Tecnologías utilizadas

- Python
- Flask
- KeyDB
- Redis-py
- Celery
- Flask-Mail
- Gmail SMTP
- HTML5
- CSS3
- Jinja2
- JSON
- Docker
- python-dotenv

## Requisitos previos

- Python instalado.
- Docker Desktop instalado y ejecutándose.
- KeyDB disponible mediante Docker.
- Cuenta de Gmail con verificación en dos pasos.
- Contraseña de aplicación de Google para el envío de correos.

## Instalación

### 1. Descargar o copiar el proyecto

Abrir una terminal dentro de la carpeta principal del proyecto.

### 2. Iniciar KeyDB

Si el contenedor todavía no existe, ejecutar:

```bash
docker run -d --name biblioteca-keydb-server -p 6379:6379 eqalpha/keydb
```

Si el contenedor ya existe, ejecutar:

```bash
docker start biblioteca-keydb-server
```

Para comprobar la conexión:

```bash
docker exec biblioteca-keydb-server keydb-cli ping
```

La respuesta esperada es:

```text
PONG
```

### 3. Instalar dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Crear un archivo `.env` en la carpeta principal del proyecto.

Agregar las siguientes variables:

```env
KEYDB_HOST=localhost
KEYDB_PORT=6379
KEYDB_PASSWORD=
KEYDB_DB=0

SECRET_KEY=colocar_una_clave_segura

MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USE_SSL=False
MAIL_USERNAME=correo@gmail.com
MAIL_PASSWORD=contraseña_de_aplicación
MAIL_DEFAULT_SENDER=correo@gmail.com
MAIL_RECIPIENT=correo@gmail.com

CELERY_BROKER_URL=redis://localhost:6379/1
CELERY_RESULT_BACKEND=redis://localhost:6379/2
```

**Importante:** Reemplazar los valores de ejemplo por la configuración correspondiente. No publicar el archivo `.env` ni compartir contraseñas.

## Ejecución del proyecto

Para utilizar la aplicación deben estar funcionando KeyDB, Celery y Flask.

### 1. Iniciar KeyDB

```bash
docker start biblioteca-keydb-server
```

### 2. Iniciar el trabajador de Celery

Abrir una segunda terminal dentro de la carpeta del proyecto y ejecutar:

```bash
celery -A tasks.celery worker --loglevel=info --pool=solo
```

Esta terminal debe permanecer abierta mientras se ejecutan las tareas asíncronas.

### 3. Iniciar la aplicación Flask

Abrir una tercera terminal dentro de la carpeta del proyecto y ejecutar:

```bash
python app.py
```

Abrir el navegador en:

http://127.0.0.1:5000

## Monitoreo de tareas

El proyecto incluye el archivo `monitoreo.py`, que permite consultar el estado y resultado de una tarea de Celery mediante su identificador.

Ejecutar:

```bash
python monitoreo.py
```

Introducir el identificador de la tarea cuando el programa lo solicite.

Los estados principales son:

- `PENDING`: tarea pendiente o resultado no disponible.
- `STARTED`: tarea en ejecución.
- `SUCCESS`: tarea completada correctamente.
- `FAILURE`: tarea finalizada con error.

Los resultados de las tareas se conservan durante siete días.

## Almacenamiento de datos

Los libros se almacenan en KeyDB utilizando claves con el formato:

`libro:<id>`

Cada registro contiene información serializada en formato JSON.

El identificador de los libros se genera mediante un contador almacenado en:

`libros:ultimo_id`

Las imágenes de portada se guardan en:

`static/uploads/`

## Estructura del proyecto

```text
biblioteca-keydb/
│
├── app.py
├── config.py
├── database.py
├── crud.py
├── tasks.py
├── celery_app.py
├── monitoreo.py
├── requirements.txt
├── README.md
├── .env
│
├── static/
│   ├── style.css
│   └── uploads/
│
└── templates/
    ├── base.html
    ├── index.html
    ├── agregar.html
    └── editar.html
```

## Autor

Proyecto académico desarrollado para la asignatura de Programación de Computadoras IV.