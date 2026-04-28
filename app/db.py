import psycopg2
import os
from dotenv import load_dotenv

def get_db_params():

    load_dotenv()
    return{
        "host": os.getenv("DB_HOST"),
        "dbname": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "port": os.getenv("DB_PORT")
    }

#conectarse a la base de datos
def get_connection(db_params):
    conn = psycopg2.connect(**db_params)
    return conn
