
from celery.result import AsyncResult
from celery_app import celery


def consultar_tarea(id_tarea):

    tarea = AsyncResult(id_tarea, app=celery)

    print("\n--- MONITOREO DE TAREA ---")
    print("ID:", tarea.id)
    print("Estado:", tarea.state)

    if tarea.state == "SUCCESS":
        print("Resultado:", tarea.result)

    elif tarea.state == "FAILURE":
        print("Error:", tarea.result)

    elif tarea.state == "PENDING":
        print("La tarea está pendiente o su resultado no está disponible.")

    elif tarea.state == "STARTED":
        print("La tarea está ejecutándose.")

    print("--------------------------\n")


if __name__ == "__main__":

    id_tarea = input("Introduce el ID de la tarea: ").strip()

    if id_tarea:
        consultar_tarea(id_tarea)
    else:
        print("Debes introducir un ID válido.")
