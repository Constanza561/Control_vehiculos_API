from prettytable import PrettyTable
from negocio.negocio_comments import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comment_por_id,
    obtener_comments,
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


def ui_listar_comments() -> None:
    try:
        codigo, items = obtener_comments()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "postId", "Nombre", "Email"]
        for item in items[:20]:
            nombre = str(item.get("name", ""))
            if len(nombre) > 40:
                nombre = nombre[:37] + "..."
            tabla.add_row([item.get("id"), item.get("postId"), nombre, item.get("email")])
        print(f"\n[HTTP {codigo}] Total comentarios: {len(items)} (mostrando hasta 20):")
        print(tabla)
    except Exception as exc:
        print(f"Error al listar comments: {exc}")


def ui_obtener_comment_por_id() -> None:
    comment_id = _entero_minimo("Ingresa el ID del comment (>= 1): ", 1)
    if comment_id is None:
        return
    try:
        codigo, item = obtener_comment_por_id(comment_id)
        tabla = PrettyTable()
        tabla.field_names = ["Campo", "Valor"]
        for clave in ("id", "postId", "name", "email", "body"):
            tabla.add_row([clave, item.get(clave)])
        print(f"\n[HTTP {codigo}] Detalle del comment:")
        print(tabla)
    except Exception as exc:
        print(f"Error al consultar comment por ID: {exc}")


def ui_crear_comment() -> None:
    post_id = _entero_minimo("Ingresa postId (>= 1): ", 1)
    if post_id is None:
        return
    name = _texto_no_vacio("Ingresa name: ")
    email = _texto_no_vacio("Ingresa email: ")
    body = _texto_no_vacio("Ingresa body: ")
    if None in (name, email, body):
        return
    try:
        codigo, creado = crear_comment(post_id, name, email, body)
        print(f"\n[HTTP {codigo}] Comment creado (prueba):")
        print(creado)
    except Exception as exc:
        print(f"Error al crear comment: {exc}")


def ui_actualizar_comment() -> None:
    comment_id = _entero_minimo("Ingresa el ID del comment a actualizar (>= 1): ", 1)
    post_id = _entero_minimo("Ingresa postId (>= 1): ", 1)
    if None in (comment_id, post_id):
        return
    name = _texto_no_vacio("Ingresa nuevo name: ")
    email = _texto_no_vacio("Ingresa nuevo email: ")
    body = _texto_no_vacio("Ingresa nuevo body: ")
    if None in (name, email, body):
        return
    try:
        codigo, actualizado = actualizar_comment(comment_id, post_id, name, email, body)
        print(f"\n[HTTP {codigo}] Comment actualizado (prueba):")
        print(actualizado)
    except Exception as exc:
        print(f"Error al actualizar comment: {exc}")


def ui_eliminar_comment() -> None:
    comment_id = _entero_minimo("Ingresa el ID del comment a eliminar (>= 1): ", 1)
    if comment_id is None:
        return
    try:
        codigo, eliminado = eliminar_comment(comment_id)
        print(f"\n[HTTP {codigo}] Comment eliminado (prueba):")
        print(eliminado)
    except Exception as exc:
        print(f"Error al eliminar comment: {exc}")
