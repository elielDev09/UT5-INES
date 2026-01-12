import src.crud.crud_artistas as artista
import src.crud.crud_discos as discos
import src.crud.crud_ventas as ventas
import src.crud.crud_consultas as consultas

color_rosa = "\033[38;5;213m"
reset_color = "\033[0m"


def mostrar_menu():
    ancho = 50
    borde = f"{color_rosa}+" + "-" * (ancho - 2) + f"+{reset_color}"

    print()
    print(borde)
    titulo = "MENU"
    print(f"{color_rosa}|" + titulo.center(ancho - 2) + f"|{reset_color}")
    print(borde)

    opciones = [
        "Gestionar artistas",
        "Gestionar discos",
        "Gestionar ventas",
        "Consultas",
    ]

    for i, opcion in enumerate(opciones, start=1):
        print(f"  {color_rosa}{i}. {reset_color}{opcion}")
    print(f"  {color_rosa}0. {reset_color}Salir del programa")
    print(borde)
    print()


def mostrar_submenu(indice: int):
    """
    0: artistas, 1: discos, 2: ventas, 3: consultas, 4: transacción.
    """
    ancho = 50
    borde = f"{color_rosa}+" + "-" * (ancho - 2) + f"+{reset_color}"

    titulos = ["ARTISTAS", "DISCOS", "VENTAS", "CONSULTAS", "TRANSACCION"]

    opciones_por_menu = {
        0: [
            "Crear artista",
            "Ver artista por ID",
            "Actualizar artista por ID",
            "Borrar artista por ID",
            "Listar artistas",
        ],
        1: [
            "Crear disco",
            "Ver disco por ID",
            "Actualizar disco por ID",
            "Borrar disco por ID",
            "Listar discos",
        ],
        2: [
            "Crear venta",
            "Ver venta por ID",
            "Actualizar venta por ID",
            "Borrar venta por ID",
            "Listar ventas",
        ],
        3: [
            "Discos por género",
            "Discos comprados por cliente",
            "Artistas de un disco",
        ],
        4: [
            "Crear venta normal",
            "Crear venta con transacción compuesta",
        ],
    }

    print()
    print(borde)
    titulo = titulos[indice]
    print(f"{color_rosa}|" + titulo.center(ancho - 2) + f"|{reset_color}")
    print(borde)

    opciones = opciones_por_menu.get(indice, [])
    for i, opcion in enumerate(opciones, start=1):
        print(f"  {color_rosa}{i}. {reset_color}{opcion}")
    print(f"  {color_rosa}0. {reset_color}Volver")
    print(borde)
    print()

def _leer_lista_cadenas(mensaje: str) -> list[str]:
    texto = input(mensaje)
    if not texto.strip():
        return []
    return [t.strip() for t in texto.split(",")]

def _leer_lista_int(mensaje: str) -> list[int]:
    texto = input(mensaje)
    if not texto.strip():
        return []
    try:
        return [int(x.strip()) for x in texto.split(",")]
    except ValueError:
        print("Lista de enteros no válida.")
        return []

def menu_artistas():
    while True:
        mostrar_submenu(0)
        sub_opt = input("Introduce una opción: ")
        match sub_opt:
            case "1":  # Crear artista
                nombre = input("Nombre: ")
                apellido = input("Apellido: ")
                nacionalidad = input("Nacionalidad: ")
                try:
                    nuevo_id = artista.crear_artista(nombre, apellido, nacionalidad)
                    print(f"Artista creado con id {nuevo_id}")
                except Exception as e:
                    print(f"Error al crear artista: {e}")

            case "2":  # Ver por ID
                try:
                    id_art = int(input("ID del artista: "))
                    datos = artista.obtener_artista(id_art)
                    if datos:
                        print(datos)
                    else:
                        print("Artista no encontrado.")
                except ValueError:
                    print("ID no válido.")

            case "3":  # Actualizar
                try:
                    id_art = int(input("ID del artista: "))
                    nombre = input("Nuevo nombre: ")
                    apellido = input("Nuevo apellido: ")
                    nacionalidad = input("Nueva nacionalidad: ")
                    ok = artista.actualizar_artista(
                        id_art, nombre, apellido, nacionalidad
                    )
                    print("Artista actualizado." if ok else "No se encontró el artista.")
                except ValueError:
                    print("ID no válido.")

            case "4":  # Borrar
                try:
                    id_art = int(input("ID del artista: "))
                    ok = artista.borrar_artista(id_art)
                    print("Artista borrado." if ok else "No se encontró el artista.")
                except ValueError:
                    print("ID no válido.")

            case "5":  # Listar
                try:
                    lista = artista.listar_artistas()
                    if not lista:
                        print("No hay artistas registrados.")
                    else:
                        for a in lista:
                            print(a)
                except AttributeError:
                    print("Función listar_artistas() no implementada.")

            case "0":
                break

            case _:
                print("Opción no válida.")

def menu_discos():
    while True:
        mostrar_submenu(1)
        sub_opt = input("Introduce una opción: ")
        match sub_opt:
            case "1":  # Crear disco
                titulo = input("Título: ")
                try:
                    anio = int(input("Año de lanzamiento: "))
                except ValueError:
                    print("Año no válido.")
                    continue

                generos = _leer_lista_cadenas(
                    "Géneros (separados por comas): "
                )
                artistas_ids = _leer_lista_int(
                    "IDs de artistas (separados por comas): "
                )
                try:
                    nuevo_id = discos.crear_disco(
                        titulo, anio, generos, artistas_ids
                    )
                    print(f"Disco creado con id {nuevo_id}")
                except Exception as e:
                    print(f"Error al crear disco: {e}")

            case "2":  # Ver por ID
                try:
                    id_disco = int(input("ID del disco: "))
                    d = discos.obtener_disco(id_disco)
                    print(d if d else "Disco no encontrado.")
                except ValueError:
                    print("ID no válido.")

            case "3":  # Actualizar
                try:
                    id_disco = int(input("ID del disco: "))
                except ValueError:
                    print("ID no válido.")
                    continue

                titulo = input("Nuevo título: ")
                try:
                    anio = int(input("Nuevo año de lanzamiento: "))
                except ValueError:
                    print("Año no válido.")
                    continue

                generos = _leer_lista_cadenas(
                    "Nuevos géneros (separados por comas): "
                )
                artistas_ids = _leer_lista_int(
                    "Nuevos IDs de artistas (separados por comas): "
                )

                try:
                    ok = discos.actualizar_disco(
                        id_disco, titulo, anio, generos, artistas_ids
                    )
                    print("Disco actualizado." if ok else "No se encontró el disco.")
                except Exception as e:
                    print(f"Error al actualizar disco: {e}")

            case "4":  # Borrar
                try:
                    id_disco = int(input("ID del disco: "))
                    ok = discos.borrar_disco(id_disco)
                    print("Disco borrado." if ok else "No se encontró el disco.")
                except ValueError:
                    print("ID no válido.")

            case "5":  # Listar
                try:
                    lista = discos.listar_discos()
                    if not lista:
                        print("No hay discos registrados.")
                    else:
                        for d in lista:
                            print(d)
                except AttributeError:
                    print("Función listar_discos() no implementada.")

            case "0":
                break

            case _:
                print("Opción no válida.")

def menu_ventas():
    while True:
        mostrar_submenu(2)
        sub_opt = input("Introduce una opción: ")
        match sub_opt:
            case "1":  # Crear venta
                customername = input("Nombre del cliente: ")
                saledate = input("Fecha de la venta (YYYY-MM-DD): ")
                discoscomprados = _leer_lista_int(
                    "IDs de discos comprados (separados por comas): "
                )
                try:
                    nuevo_id = ventas.crear_venta(
                        customername, saledate, discoscomprados
                    )
                    print(f"Venta creada con id {nuevo_id}")
                except Exception as e:
                    print(f"Error al crear venta: {e}")

            case "2":  # Ver por ID
                try:
                    id_venta = int(input("ID de la venta: "))
                    v = ventas.obtener_venta(id_venta)
                    print(v if v else "Venta no encontrada.")
                except ValueError:
                    print("ID no válido.")

            case "3":  # Actualizar
                try:
                    id_venta = int(input("ID de la venta: "))
                except ValueError:
                    print("ID no válido.")
                    continue

                customername = input("Nuevo nombre del cliente: ")
                saledate = input("Nueva fecha (YYYY-MM-DD): ")
                discoscomprados = _leer_lista_int(
                    "Nuevos IDs de discos (separados por comas): "
                )

                try:
                    ok = ventas.actualizar_venta(
                        id_venta, customername, saledate, discoscomprados
                    )
                    print("Venta actualizada." if ok else "No se encontró la venta.")
                except Exception as e:
                    print(f"Error al actualizar venta: {e}")

            case "4":  # Borrar
                try:
                    id_venta = int(input("ID de la venta: "))
                    ok = ventas.borrar_venta(id_venta)
                    print("Venta borrada." if ok else "No se encontró la venta.")
                except ValueError:
                    print("ID no válido.")

            case "5":  # Listar
                try:
                    lista = ventas.listar_ventas()
                    if not lista:
                        print("No hay ventas registradas.")
                    else:
                        for v in lista:
                            print(v)
                except AttributeError:
                    print("Función listar_ventas() no implementada.")

            case "0":
                break

            case _:
                print("Opción no válida.")

def menu_consultas():
    while True:
        mostrar_submenu(3)
        sub_opt = input("Introduce una opción: ")
        match sub_opt:
            case "1":  # Discos por género
                genero = input("Género: ")
                resultados = consultas.discos_por_genero(genero)
                if not resultados:
                    print("No se encontraron discos para ese género.")
                else:
                    for d in resultados:
                        print(d)

            case "2":  # Discos comprados por cliente
                cliente = input("Nombre del cliente: ")
                resultados = consultas.discos_por_cliente(cliente)
                if not resultados:
                    print("El cliente no tiene compras registradas.")
                else:
                    for d in resultados:
                        print(d)

            case "3":  # Artistas de un disco
                try:
                    id_disco = int(input("ID del disco: "))
                except ValueError:
                    print("ID no válido.")
                    continue
                resultados = consultas.artistas_de_disco(id_disco)
                if not resultados:
                    print("No se encontraron artistas para ese disco.")
                else:
                    for a in resultados:
                        print(a)

            case "0":
                break

            case _:
                print("Opción no válida.")

if __name__ == "__main__":
    while True:
        mostrar_menu()
        opt = input("Introduce una opción: ")
        match opt:
            case "1":
                menu_artistas()

            case "2":
                menu_discos()

            case "3":
                menu_ventas()

            case "4":
                menu_consultas()

            case "0":
                print("Saliendo del programa...")
                break

            case _:
                print("Opción no válida. Por favor, inténtelo de nuevo.")
