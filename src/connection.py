import os
import psycopg2
from psycopg2 import OperationalError
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

def get_connection():
    """
    Crea y devuelve una conexión nueva a la base de datos PostgreSQL.

    Lanza una OperationalError si no se puede conectar.
    """

    try:
        conn = psycopg2.connect(
            host="localhost",                     
            port=5432,                             
            user=os.getenv("POSTGRES_USER"),      
            password=os.getenv("POSTGRES_PASSWORD"),  
            dbname=os.getenv("POSTGRES_DB")        
        )
        return conn
    
    except OperationalError as e:
        raise OperationalError(f"Error al conectar con la base de datos: {e}")
    
    except Exception as e:
        raise Exception(f"Error inesperado al crear la conexión: {e}")
    

if __name__ == "__main__":
    conn = None
    try:
        conn = get_connection()
        print("Conexión establecida correctamente.")

        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()
            print(f"Versión de PostgreSQL: {version[0]}")

    except Exception as e:
        print(f"Ocurrió un error en la prueba de conexión: {e}")

    finally:
        if conn is not None:
            conn.close()
            print("Conexión cerrada.")