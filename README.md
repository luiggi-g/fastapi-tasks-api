# FastAPI Tasks API

API REST desarrollada con FastAPI para gestión de tareas (CRUD completo), siguiendo arquitectura por capas.

## Tecnologías

* Python
* FastAPI
* PostgreSQL
* psycopg2
* Pydantic

## Arquitectura

* `routers/` → endpoints
* `services.py` → lógica de negocio
* `models.py` → queries SQL
* `db.py` → conexión a base de datos
* `schemas.py` → validación de datos

## Endpoints

* GET /tasks → listar tareas
* GET /tasks/{id} → obtener tarea
* POST /tasks → crear tarea
* PUT /tasks/{id} → completar tarea
* DELETE /tasks/{id} → eliminar tarea

## Instalación

```bash
git clone <repo>
cd <repo>
python -m venv venv
source venv/bin/activate  
pip install -r requirements.txt
```

## ejecutar

```bash
uvicorn app.main:app --reload
```

## Documentación

Swagger disponible en:

```
http://127.0.0.1:8000/docs
```
