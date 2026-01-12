import pytest
from src.connection import get_connection
from src.crud import crud_discos


@pytest.fixture(autouse=True)
def limpiar_tabla_discos():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM discos;")
        conn.commit()
    finally:
        conn.close()


def test_crear_y_obtener_disco():
    # Arrange
    titulo = "Disco de prueba"
    anio = 2024
    generos = ["rock", "pop"]
    artistas_ids = [1, 2]

    # Act
    nuevo_id = crud_discos.crear_disco(titulo, anio, generos, artistas_ids)
    disco = crud_discos.obtener_disco(nuevo_id)

    # Assert
    assert disco is not None
    assert disco["id_disco"] == nuevo_id
    assert disco["titulo"] == titulo
    assert disco["anio_lanzamiento"] == anio
    assert disco["generos"] == generos
    assert disco["artistas_ids"] == artistas_ids


def test_actualizar_disco():
    nuevo_id = crud_discos.crear_disco(
        "Viejo título", 2020, ["rock"], [1]
    )

    ok = crud_discos.actualizar_disco(
        nuevo_id,
        "Nuevo título",
        2021,
        ["rock", "metal"],
        [1, 3],
    )
    disco = crud_discos.obtener_disco(nuevo_id)

    assert ok is True
    assert disco["titulo"] == "Nuevo título"
    assert disco["anio_lanzamiento"] == 2021
    assert disco["generos"] == ["rock", "metal"]
    assert disco["artistas_ids"] == [1, 3]


def test_borrar_disco():
    nuevo_id = crud_discos.crear_disco(
        "Temporal", 2022, ["pop"], [1]
    )

    ok = crud_discos.borrar_disco(nuevo_id)
    disco = crud_discos.obtener_disco(nuevo_id)

    assert ok is True
    assert disco is None
