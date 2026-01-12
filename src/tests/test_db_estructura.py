from src.connection import get_connection

def test_tipo_artist_type_existe():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT 1
                FROM pg_type
                WHERE typname = 'artist_type';
            """)
            assert cur.fetchone() is not None
    finally:
        conn.close()

def test_tipo_sale_info_existe():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT 1
                FROM pg_type
                WHERE typname = 'sale_info';
            """)
            assert cur.fetchone() is not None
    finally:
        conn.close()

def test_tablas_existen():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT tablename
                FROM pg_tables
                WHERE schemaname = 'public'
                  AND tablename IN ('artistas', 'discos', 'ventas');
            """)
            tablas = {row[0] for row in cur.fetchall()}
        assert tablas == {'artistas', 'discos', 'ventas'}
    finally:
        conn.close()