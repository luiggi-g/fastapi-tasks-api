from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import Depends
from app.services import ver_tarea_service
from app.services import crear_tarea_service
from app.services import completar_tarea_service
from app.services import eliminar_tarea_service
from app.db import get_db_params
from app.schemas import TareaResponse
from app.schemas import TareaCreate

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.get ("/{task_id}",response_model=TareaResponse)
def get_task(task_id:int,db_params=Depends(get_db_params)):
    result = ver_tarea_service(db_params,task_id)
    if not result:
        raise HTTPException(status_code=404,detail="tarea no encontrada")
    return result

@router.post("/",response_model=TareaResponse,status_code=201)
def create_task(tarea: TareaCreate,db_params=Depends(get_db_params)):
    result = crear_tarea_service(db_params, tarea.titulo)

    if not result:
        raise HTTPException(status_code=500,detail='Error al crear la tarea')
    return result

@router.put("/{task_id}")
def complete_task(task_id: int,db_params=Depends(get_db_params)):
    result = completar_tarea_service(db_params, task_id)

    if not result:
        raise HTTPException(status_code=404,detail="tarea no encontrada")
    return {"mensaje": "tarea completada"}

@router.delete("/{task_id}")
def delete_task(task_id: int,db_params=Depends(get_db_params)):
    result = eliminar_tarea_service(db_params, task_id)

    if not result:
        raise HTTPException(status_code=404,detail="tarea no realiazada")
    return {"mensaje": "tarea eliminada"}