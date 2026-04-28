from app.models import get_tasks
from app.models import create_task
from app.models import complete_task
from app.models import delete_task



def ver_tarea_service (db_params,task_id):
    rows = get_tasks(db_params,task_id)
    if not row:
        return None
    return {
        "id": rows[0],
        "titulo": rows[1],
        "completado": rows[2]
    } 

def crear_tarea_service (db_params,titulo):
    rows = create_task(db_params, titulo)
    if not rows:
        return None
    return {
        "id": rows[0],
        "titulo":rows[1],
        "completado":rows[2]
    }

def completar_tarea_service (db_params,task_id):
    complete_task(db_params, task_id)
    return True

def eliminar_tarea_service (db_params,task_id):
    delete_task(db_params, task_id)
    return True