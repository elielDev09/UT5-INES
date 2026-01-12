# src/crud/crud_discos.py
from psycopg2 import Error
from src.connection import get_connection


def crear_disco(titulo: str,
                anio_lanzamiento: int,
                generos: list[str],
                artistas_ids: list[int]) -> int:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                INSERT INTO discos (titulo, anio_lanzamiento, generos, artistas_ids)
                VALUES (%s, %s, %s, %s)
                RETURNING id_disco;
            """
            cur.execute(query, (titulo, anio_lanzamiento, generos, artistas_ids))
            new_id = cur.fetchone()[0]
        conn.commit()
        return new_id
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al crear disco: {e}")
        raise
    finally:
        if conn:
            conn.close()


def obtener_disco(id_disco: int) -> dict | None:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                SELECT id_disco, titulo, anio_lanzamiento, generos, artistas_ids
                FROM discos
                WHERE id_disco = %s;
            """
            cur.execute(query, (id_disco,))
            row = cur.fetchone()
            if not row:
                return None
            return {
                "id_disco": row[0],
                "titulo": row[1],
                "anio_lanzamiento": row[2],
                "generos": row[3],
                "artistas_ids": row[4],
            }
    finally:
        if conn:
            conn.close()


def actualizar_disco(id_disco: int,
                     titulo: str,
                     anio_lanzamiento: int,
                     generos: list[str],
                     artistas_ids: list[int]) -> bool:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                UPDATE discos
                SET titulo = %s,
                    anio_lanzamiento = %s,
                    generos = %s,
                    artistas_ids = %s
                WHERE id_disco = %s;
            """
            cur.execute(
                query,
                (titulo, anio_lanzamiento, generos, artistas_ids, id_disco),
            )
            filas = cur.rowcount
        conn.commit()
        return filas > 0
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al actualizar disco: {e}")
        raise
    finally:
        if conn:
            conn.close()


def borrar_disco(id_disco: int) -> bool:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = "DELETE FROM discos WHERE id_disco = %s;"
            cur.execute(query, (id_disco,))
            filas = cur.rowcount
        conn.commit()
        return filas > 0
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al borrar disco: {e}")
        raise
    finally:
        if conn:
            conn.close()


def listar_discos() -> list[dict]:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id_disco, titulo, anio_lanzamiento, generos, artistas_ids
                FROM discos
                ORDER BY id_disco;
            """)
            filas = cur.fetchall()
            return [
                {
                    "id_disco": f[0],
                    "titulo": f[1],
                    "anio_lanzamiento": f[2],
                    "generos": f[3],
                    "artistas_ids": f[4],
                }
                for f in filas
            ]
    finally:
        if conn:
            conn.close()
