from prettytable import PrettyTable
from negocio.negocio_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photo_por_id,
    obtener_photos,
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


def ui_listar_photos() -> None:
    try:
        codigo, items = obtener_photos()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "albumId", "Título", "URL"]
        for item in items[:20]:
            titulo = str(item.get("title", ""))
            if len(titulo) > 40:
                titulo = titulo[:37] + "..."
            tabla.add_row([item.get("id"), item.get("albumId"), titulo, item.get("url")])
        print(f"\n[HTTP {codigo}] Total fotos: {len(items)} (mostrando hasta 20):")
        print(tabla)
    except Exception as exc:
        print(f"Error al listar photos: {exc}")


def ui_obtener_photo_por_id() -> None:
    photo_id = _entero_minimo("Ingresa el ID de la photo (>= 1): ", 1)
    if photo_id is None:
        return
    try:
        codigo, item = obtener_photo_por_id(photo_id)
        tabla = PrettyTable()
        tabla.field_names = ["Campo", "Valor"]
        for clave in ("id", "albumId", "title", "url", "thumbnailUrl"):
            tabla.add_row([clave, item.get(clave)])
        print(f"\n[HTTP {codigo}] Detalle de la photo:")
        print(tabla)
    except Exception as exc:
        print(f"Error al consultar photo por ID: {exc}")


def ui_crear_photo() -> None:
    album_id = _entero_minimo("Ingresa albumId (>= 1): ", 1)
    title = _texto_no_vacio("Ingresa title: ")
    url = _texto_no_vacio("Ingresa url: ")
    thumb = _texto_no_vacio("Ingresa thumbnailUrl: ")
    if None in (album_id, title, url, thumb):
        return
    try:
        codigo, creado = crear_photo(album_id, title, url, thumb)
        print(f"\n[HTTP {codigo}] Photo creada (prueba):")
        print(creado)
    except Exception as exc:
        print(f"Error al crear photo: {exc}")


def ui_actualizar_photo() -> None:
    photo_id = _entero_minimo("Ingresa el ID de la photo a actualizar (>= 1): ", 1)
    album_id = _entero_minimo("Ingresa albumId (>= 1): ", 1)
    title = _texto_no_vacio("Ingresa nuevo title: ")
    url = _texto_no_vacio("Ingresa nueva url: ")
    thumb = _texto_no_vacio("Ingresa nuevo thumbnailUrl: ")
    if None in (photo_id, album_id, title, url, thumb):
        return
    try:
        codigo, actualizado = actualizar_photo(photo_id, album_id, title, url, thumb)
        print(f"\n[HTTP {codigo}] Photo actualizada (prueba):")
        print(actualizado)
    except Exception as exc:
        print(f"Error al actualizar photo: {exc}")


def ui_eliminar_photo() -> None:
    photo_id = _entero_minimo("Ingresa el ID de la photo a eliminar (>= 1): ", 1)
    if photo_id is None:
        return
    try:
        codigo, eliminado = eliminar_photo(photo_id)
        print(f"\n[HTTP {codigo}] Photo eliminada (prueba):")
        print(eliminado)
    except Exception as exc:
        print(f"Error al eliminar photo: {exc}")
