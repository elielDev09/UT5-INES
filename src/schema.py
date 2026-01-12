from psycopg2 import DatabaseError
from connection import get_connection  

def recreate_types_and_tables():
    """
    Elimina (si existen) y vuelve a crear los tipos compuestos y las tablas
    para la tienda de música.
    """
    conn = None
    try:
        conn = get_connection()

        with conn:
            with conn.cursor() as cur:
                # 1. Eliminar tablas
                cur.execute("""
                    DROP TABLE IF EXISTS ventas;
                    DROP TABLE IF EXISTS discos;
                    DROP TABLE IF EXISTS artistas;
                """)

                # 2. Eliminar tipos
                cur.execute("""
                    DROP TYPE IF EXISTS sale_info;
                    DROP TYPE IF EXISTS artist_type;
                """)

                # 3. Crear tipo compuesto artist_type
                cur.execute("""
                    CREATE TYPE artist_type AS (
                        nombre       VARCHAR(50),
                        apellido     VARCHAR(50),
                        nacionalidad VARCHAR(50)
                    );
                """)

                # 4. Crear tipo compuesto sale_info
                cur.execute("""
                    CREATE TYPE sale_info AS (
                        customer_name    VARCHAR(100),
                        sale_date        DATE,
                        discos_comprados INTEGER[]
                    );
                """)

                # 5. Crear tabla artistas
                cur.execute("""
                    CREATE TABLE artistas (
                        id_artista SERIAL PRIMARY KEY,
                        datos      artist_type NOT NULL
                    );
                """)

                # 6. Crear tabla discos
                cur.execute("""
                    CREATE TABLE discos (
                        id_disco         SERIAL PRIMARY KEY,
                        titulo           VARCHAR(200) NOT NULL,
                        anio_lanzamiento INTEGER,
                        generos          VARCHAR(50)[] NOT NULL,
                        artistas_ids     INTEGER[] NOT NULL
                    );
                """)

                # 7. Crear tabla ventas
                cur.execute("""
                    CREATE TABLE ventas (
                        id_venta   SERIAL PRIMARY KEY,
                        info_venta sale_info NOT NULL
                    );
                """)

        print("Tipos y tablas recreados correctamente (datos eliminados).")

    except (Exception, DatabaseError) as e:
        print(f"Error al recrear tipos/tablas: {e}")

    finally:
        if conn is not None:
            conn.close()
            print("Conexión cerrada.")


if __name__ == "__main__":
    recreate_types_and_tables()