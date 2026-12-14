from prettytable import PrettyTable
from negocio.negocio_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_album_por_id,
    obtener_albums,
)


def _entero_minimo(mensaje: str, minimo: int = 1) -> int | None:
    raw = input(mensaje).strip()
    if not raw.isdigit() or int(raw) < minimo:
        print(f"Entrada inválida: ingresa un entero >= {minimo}.")
        return None
    return int(raw)


def _texto_no_vacio(mensaje: str) -> str | None:
    texto = input(mensaje).strip()
    if not texto:
        print("El campo no puede quedar vacío.")
        return None
    return texto


def ui_listar_albums() -> None:
    try:
        codigo, items = obtener_albums()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "userId", "Título"]
        for item in items[:20]:
            titulo = str(item.get("title", ""))
            if len(titulo) > 60:
                titulo = titulo[:57] + "..."
            tabla.add_row([item.get("id"), item.get("userId"), titulo])
        print(f"\n[HTTP {codigo}] Total álbumes: {len(items)} (mostrando hasta 20):")
        print(tabla)
    except Exception as exc:
        print(f"Error al listar albums: {exc}")


def ui_obtener_album_por_id() -> None:
    album_id = _entero_minimo("Ingresa el ID del álbum (>= 1): ", 1)
    if album_id is None:
        return
    try:
        codigo, item = obtener_album_por_id(album_id)
        tabla = PrettyTable()
        tabla.field_names = ["Campo", "Valor"]
        for clave in ("id", "userId", "title"):
            tabla.add_row([clave, item.get(clave)])
        print(f"\n[HTTP {codigo}] Detalle del álbum:")
        print(tabla)
    except Exception as exc:
        print(f"Error al consultar album por ID: {exc}")


def ui_crear_album() -> None:
    user_id = _entero_minimo("Ingresa userId (>= 1): ", 1)
    title = _texto_no_vacio("Ingresa title: ")
    if user_id is None or title is None:
        return
    try:
        codigo, creado = crear_album(user_id, title)
        print(f"\n[HTTP {codigo}] Álbum creado (prueba):")
        print(creado)
    except Exception as exc:
        print(f"Error al crear album: {exc}")


def ui_actualizar_album() -> None:
    album_id = _entero_minimo("Ingresa el ID del álbum a actualizar (>= 1): ", 1)
    user_id = _entero_minimo("Ingresa userId (>= 1): ", 1)
    title = _texto_no_vacio("Ingresa nuevo title: ")
    if None in (album_id, user_id, title):
        return
    try:
        codigo, actualizado = actualizar_album(album_id, user_id, title)
        print(f"\n[HTTP {codigo}] Álbum actualizado (prueba):")
        print(actualizado)
    except Exception as exc:
        print(f"Error al actualizar album: {exc}")


def ui_eliminar_album() -> None:
    album_id = _entero_minimo("Ingresa el ID del álbum a eliminar (>= 1): ", 1)
    if album_id is None:
        return
    try:
        codigo, eliminado = eliminar_album(album_id)
        print(f"\n[HTTP {codigo}] Álbum eliminado (prueba):")
        print(eliminado)
    except Exception as exc:
        print(f"Error al eliminar album: {exc}")
