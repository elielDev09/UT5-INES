import pytest
from src.connection import get_connection
from src.crud import crud_ventas


@pytest.fixture(autouse=True)
def limpiar_tabla_ventas():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM ventas;")
        conn.commit()
    finally:
        conn.close()


def test_crear_y_obtener_venta():
    customer = "Cliente Test"
    fecha = "2024-01-01"
    discos_comprados = [1, 2, 3]

    nuevo_id = crud_ventas.crear_venta(customer, fecha, discos_comprados)
    venta = crud_ventas.obtener_venta(nuevo_id)

    assert venta is not None
    assert venta["id_venta"] == nuevo_id
    assert venta["customer_name"] == customer
    assert str(venta["sale_date"]) == fecha
    assert venta["discos_comprados"] == discos_comprados


def test_actualizar_venta():
    nuevo_id = crud_ventas.crear_venta(
        "Cliente A", "2024-01-01", [1]
    )

    ok = crud_ventas.actualizar_venta(
        nuevo_id,
        "Cliente B",
        "2024-02-02",
        [2, 3],
    )
    venta = crud_ventas.obtener_venta(nuevo_id)

    assert ok is True
    assert venta["customer_name"] == "Cliente B"
    assert str(venta["sale_date"]) == "2024-02-02"
    assert venta["discos_comprados"] == [2, 3]


def test_borrar_venta():
    nuevo_id = crud_ventas.crear_venta(
        "Cliente X", "2024-03-03", [5]
    )

    ok = crud_ventas.borrar_venta(nuevo_id)
    venta = crud_ventas.obtener_venta(nuevo_id)

    assert ok is True
    assert venta is None
