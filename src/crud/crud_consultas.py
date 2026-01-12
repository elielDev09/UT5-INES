# src/crud/crud_consultas.py
from src.connection import get_connection

def discos_por_genero(genero: str) -> list[dict]:
    """
    Devuelve discos que incluyen un género musical específico.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                SELECT id_disco, titulo, anio_lanzamiento, generos, artistas_ids
                FROM discos
                WHERE %s = ANY(generos);
            """
            cur.execute(query, (genero,))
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


def discos_por_cliente(customer_name: str) -> list[dict]:
    """
    Devuelve los discos que ha comprado un cliente determinado.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                SELECT DISTINCT d.id_disco,
                                d.titulo,
                                d.anio_lanzamiento,
                                d.generos,
                                d.artistas_ids
                FROM ventas v
                JOIN discos d
                  ON d.id_disco = ANY((v.info_venta).discos_comprados)
                WHERE (v.info_venta).customer_name = %s;
            """
            cur.execute(query, (customer_name,))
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


def artistas_de_disco(id_disco: int) -> list[dict]:
    """
    Devuelve los artistas que han colaborado en un disco específico.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                SELECT a.id_artista,
                       (a.datos).nombre,
                       (a.datos).apellido,
                       (a.datos).nacionalidad
                FROM discos d
                JOIN artistas a
                  ON a.id_artista = ANY(d.artistas_ids)
                WHERE d.id_disco = %s;
            """
            cur.execute(query, (id_disco,))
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
