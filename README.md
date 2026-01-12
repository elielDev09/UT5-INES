# Tienda de música – PostgreSQL + Python

Práctica de BD Objeto‑Relacional con PostgreSQL y Python (psycopg2).  
El objetivo es gestionar discos, artistas y ventas usando tipos compuestos, arrays y CRUD desde Python.

## Entorno

- PostgreSQL y pgAdmin en Docker.
- Python 3 con entorno virtual.
- Librerías: `psycopg2-binary`, `python-dotenv`, `pytest`.

La conexión se hace con `get_connection()` (módulo `src/connection.py`), que usa variables de entorno para usuario, contraseña y base de datos.

## Esquema de la base de datos

Se han definido dos **tipos compuestos** y tres **tablas** principales. 

Tipos compuestos:

- `artist_type (nombre, apellido, nacionalidad)`.
- `sale_info (customer_name, sale_date, discos_comprados INTEGER[])`. 

Tablas:

- `artistas(id_artista SERIAL, datos artist_type NOT NULL)`.
- `discos(id_disco SERIAL, titulo, anio_lanzamiento, generos VARCHAR(50)[], artistas_ids INTEGER[])`.
- `ventas(id_venta SERIAL, info_venta sale_info NOT NULL)`. 

Los arrays se usan para:

- Varios géneros por disco (`generos`).
- Lista de artistas por disco (`artistas_ids`).
- Lista de discos en una venta (`discos_comprados`). 

> Nota: al usar arrays de IDs no hay FOREIGN KEY clásica; la integridad se controlará desde el código Python al hacer los CRUD.

## Pruebas automatizadas (pytest)

Se han creado tests básicos en `src/tests`:

- `test_db_basico.py`: comprueba que la conexión funciona (`SELECT 1`).  
- `test_db_estructura.py`: comprueba que existen los tipos `artist_type`, `sale_info` y las tablas  
  `artistas`, `discos`, `ventas`. 
- `test_crud_artistas.py`: verifica las operaciones de crear, leer por id, actualizar y borrar artistas.
- `test_crud_discos.py`: verifica las operaciones de crear, leer por id, actualizar y borrar discos.
- `test_crud_ventas.py`: verifica las operaciones de crear, leer por id, actualizar y borrar ventas usando el tipo compuesto sale_info.

Pytest está configurado con `pytest.ini` para poder importar `src.connection` y localizar los tests.