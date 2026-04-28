from app.services import ver_tarea_service
from app.services import crear_tarea_service
from app.services import completar_tarea_service
from app.services import eliminar_tarea_service


def ver_tarea_cli(db_params):
    rows = ver_tarea_service(db_params)
    if not rows:
        print("no hay tareas aun")
        return
    for row in rows:
        print (f"id: {row[0]}, titulo: {row[1]}, completado: {row[2]}")


def crear_tarea_cli(db_params):
    try:
        titulo = input("ingresa el titulo de la tarea: ")    
        resultado = crear_tarea_service(db_params, titulo)
        if resultado:
            print ('tarea creada con exito')
        else:
            print("titulo invalido")
    except Exception as e:
        print (f'ERROR CREAR TAREA, {e}')

def completar_tarea_cli (db_params):
    try:
        task_id = int(input("ingrese el ID de la tarea a completar: "))
        resultado = completar_tarea_service(db_params, task_id)
        if resultado:
            print ('tarea creada con exito')
        else:
            print("id invalido")
    except Exception as e:
        print (f'error al completar la tarea, {e}')

def eliminar_tarea_cli(db_params):
    try:
        task_id = int(input("ingrese el ID de la tarea a eliminar: "))
        resultado = eliminar_tarea_service(db_params,task_id)
        if resultado:
            print ('tarea eliminada con exito')
        else:
            print("id invalido")
    except Exception as e:
        print (f'error al eliminar la tarea, {e}')