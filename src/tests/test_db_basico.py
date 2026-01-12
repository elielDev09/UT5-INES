from src.connection import get_connection

def test_conexion_ok():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
            result = cur.fetchone()
        assert result[0] == 1
    finally:
        conn.close()