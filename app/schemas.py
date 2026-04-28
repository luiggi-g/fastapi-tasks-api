from pydantic import BaseModel

class TareaCreate(BaseModel):
    titulo: str

class TareaResponse(BaseModel):
    id: int
    titulo: str
    completado: bool
