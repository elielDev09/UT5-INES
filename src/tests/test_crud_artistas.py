import pytest
from src.connection import get_connection
from src.crud import crud_artistas


@pytest.fixture(autouse=True)
def limpiar_tabla_artistas():
    """
    Antes de cada test, borra el contenido de la tabla artistas.
    Así los tests no se pisan entre sí.
    """
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM artistas;")
        conn.commit()
    finally:
        conn.close()


def test_crear_y_obtener_artista():
    # Arrange
    nombre = "Juan"
    apellido = "Pérez"
    nacionalidad = "España"

    # Act
    nuevo_id = crud_artistas.crear_artista(nombre, apellido, nacionalidad)
    artista = crud_artistas.obtener_artista(nuevo_id)

    # Assert
    assert artista is not None
    assert artista["id_artista"] == nuevo_id
    assert artista["nombre"] == nombre
    assert artista["apellido"] == apellido
    assert artista["nacionalidad"] == nacionalidad


def test_actualizar_artista():
    # Arrange: crear primero
    nuevo_id = crud_artistas.crear_artista("Ana", "López", "España")

    # Act: actualizar
    ok = crud_artistas.actualizar_artista(
        nuevo_id, "Ana María", "López", "México"
    )
    artista = crud_artistas.obtener_artista(nuevo_id)

    # Assert
    assert ok is True
    assert artista["nombre"] == "Ana María"
    assert artista["nacionalidad"] == "México"


def test_borrar_artista():
    # Arrange
    nuevo_id = crud_artistas.crear_artista("Luis", "García", "Chile")

    # Act
    ok = crud_artistas.borrar_artista(nuevo_id)
    artista = crud_artistas.obtener_artista(nuevo_id)

    # Assert
    assert ok is True
    assert artista is None
