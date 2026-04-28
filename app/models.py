import psycopg2
from app.db import get_connection

def create_table (db_params):

    #conectar con la bd
    conn = get_connection(db_params)
    cur = conn.cursor()


    #crear tabla si esta no existe
    cur.execute('''
        CREATE TABLE IF NOT EXISTS tasks(
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            completed BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    #comit para guardar
    conn.commit()
    #cerrar conexion y cursor
    cur.close()
    conn.close()

def create_task(db_params,title):

    #conectar con la bd
    conn = get_connection(db_params)
    cur = conn.cursor()

    #insertar titulo en la db
    cur.execute('''
        INSERT INTO tasks (name,completed) VALUES (%s,%s) RETURNING id,name,completed''',(title,False))

    rows = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return rows

def get_tasks(db_params,task_id):

    #conecatr con la red 
    conn = get_connection(db_params)
    cur = conn.cursor()
    
    #insertar query
    cur.execute('''
    SELECT id,name,completed FROM tasks WHERE id= %s
    ''',(task_id,))

    rows = cur.fetchone()
    cur.close()
    conn.cursor()
    return rows

def complete_task(db_params, task_id):

    #conectar a la red
    conn = get_connection(db_params)
    cur = conn.cursor()

    #insertar query
    cur.execute('''
        UPDATE tasks SET completed = TRUE WHERE id = %s''',(task_id,))
    
    conn.commit()
    cur.close()
    conn.cursor()

def delete_task(db_params, task_id):

    #conectar a la red
    conn = get_connection(db_params)
    cur = conn.cursor()

    #insertar query 
    cur.execute('''
    DELETE FROM tasks WHERE id = %s''',(task_id,))

    conn.commit()
    cur.close()
    conn.cursor()