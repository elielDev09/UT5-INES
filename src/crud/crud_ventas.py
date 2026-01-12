# src/crud/crud_ventas.py
from psycopg2 import Error
from src.connection import get_connection


def crear_venta(customer_name: str,
                sale_date,
                discos_comprados: list[int]) -> int:
    """
    sale_date puede ser date o string 'YYYY-MM-DD'.
    """
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                INSERT INTO ventas (info_venta)
                VALUES (ROW(%s, %s, %s)::sale_info)
                RETURNING id_venta;
            """
            cur.execute(query, (customer_name, sale_date, discos_comprados))
            new_id = cur.fetchone()[0]
        conn.commit()
        return new_id
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al crear venta: {e}")
        raise
    finally:
        if conn:
            conn.close()


def obtener_venta(id_venta: int) -> dict | None:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                SELECT id_venta,
                       (info_venta).customer_name,
                       (info_venta).sale_date,
                       (info_venta).discos_comprados
                FROM ventas
                WHERE id_venta = %s;
            """
            cur.execute(query, (id_venta,))
            row = cur.fetchone()
            if not row:
                return None
            return {
                "id_venta": row[0],
                "customer_name": row[1],
                "sale_date": row[2],
                "discos_comprados": row[3],
            }
    finally:
        if conn:
            conn.close()


def actualizar_venta(id_venta: int,
                     customer_name: str,
                     sale_date,
                     discos_comprados: list[int]) -> bool:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = """
                UPDATE ventas
                SET info_venta = ROW(%s, %s, %s)::sale_info
                WHERE id_venta = %s;
            """
            cur.execute(
                query, (customer_name, sale_date, discos_comprados, id_venta)
            )
            filas = cur.rowcount
        conn.commit()
        return filas > 0
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al actualizar venta: {e}")
        raise
    finally:
        if conn:
            conn.close()


def borrar_venta(id_venta: int) -> bool:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            query = "DELETE FROM ventas WHERE id_venta = %s;"
            cur.execute(query, (id_venta,))
            filas = cur.rowcount
        conn.commit()
        return filas > 0
    except Error as e:
        if conn:
            conn.rollback()
        print(f"Error al borrar venta: {e}")
        raise
    finally:
        if conn:
            conn.close()


def listar_ventas() -> list[dict]:
    conn = None
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id_venta,
                       (info_venta).customer_name,
                       (info_venta).sale_date,
                       (info_venta).discos_comprados
                FROM ventas
                ORDER BY id_venta;
            """)
            filas = cur.fetchall()
            return [
                {
                    "id_venta": f[0],
                    "customer_name": f[1],
                    "sale_date": f[2],
                    "discos_comprados": f[3],
                }
                for f in filas
            ]
    finally:
        if conn:
            conn.close()
