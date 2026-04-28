from fastapi import FastAPI
from app.db import get_db_params
from app.services import ver_tarea_service
from app.services import crear_tarea_service
from app.services import completar_tarea_service
from app.services import eliminar_tarea_service
from app.schemas import TareaCreate
from app.schemas import TareaResponse
from fastapi import HTTPException
from app.routers import task

app = FastAPI()

app.include_router(task.router)