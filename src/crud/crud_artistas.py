# src/crud/crud_artistas.py
from psycopg2 import Error
from src.connection import get_connection


def crear_artista(nombre: str, apellido: str, nacionalidad: str) -> int:
    """
    INSERT en artistas. Devuelve el id_artista creado.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                INSERT INTO artistas (datos)
                VALUES (ROW(%s, %s, %s)::artist_type)
                RETURNING id_artista;
            """
            cur.execute(query, (nombre, apellido, nacionalidad))
            new_id = cur.fetchone()[0]
        conn.commit()
        return new_id
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al crear artista: {e}")
        raise
    finally:
        if conn:
            conn.close()


def obtener_artista(id_artista: int) -> dict | None:
    """
    SELECT por id_artista. Devuelve dict con los datos o None si no existe.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                SELECT id_artista,
                       (datos).nombre,
                       (datos).apellido,
                       (datos).nacionalidad
                FROM artistas
                WHERE id_artista = %s;
            """
            cur.execute(query, (id_artista,))
            row = cur.fetchone()
            if not row:
                return None
            return {
                "id_artista": row[0],
                "nombre": row[1],
                "apellido": row[2],
                "nacionalidad": row[3],
            }
    finally:
        if conn:
            conn.close()


def actualizar_artista(id_artista: int,
                       nombre: str,
                       apellido: str,
                       nacionalidad: str) -> bool:
    """
    UPDATE del artista. Devuelve True si se modificó alguna fila.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                UPDATE artistas
                SET datos = ROW(%s, %s, %s)::artist_type
                WHERE id_artista = %s;
            """
            cur.execute(query, (nombre, apellido, nacionalidad, id_artista))
            filas = cur.rowcount
        conn.commit()
        return filas > 0
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al actualizar artista: {e}")
        raise
    finally:
        if conn:
            conn.close()


def borrar_artista(id_artista: int) -> bool:
    """
    DELETE del artista. Devuelve True si se borró alguna fila.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = "DELETE FROM artistas WHERE id_artista = %s;"
            cur.execute(query, (id_artista,))
            filas = cur.rowcount
        conn.commit()
        return filas > 0
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al borrar artista: {e}")
        raise
    finally:
        if conn:
            conn.close()


def listar_artistas() -> list[dict]:
    """
    Devuelve una lista de todos los artistas.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id_artista,
                       (datos).nombre,
                       (datos).apellido,
                       (datos).nacionalidad
                FROM artistas
                ORDER BY id_artista;
            """)
            filas = cur.fetchall()
            return [
                {
                    "id_artista": f[0],
                    "nombre": f[1],
                    "apellido": f[2],
                    "nacionalidad": f[3],
                }
                for f in filas
            ]
    finally:
        if conn:
            conn.close()
