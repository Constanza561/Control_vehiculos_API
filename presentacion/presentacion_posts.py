from prettytable import PrettyTable
from negocio.negocio_posts import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_post_por_id,
    obtener_posts,
)


def _solicitar_entero_en_rango(mensaje: str, minimo: int, maximo: int | None = None) -> int | None:
    valor_str = input(mensaje).strip()
    if not valor_str.isdigit():
        print("Entrada inválida: debes ingresar un número entero.")
        return None
    valor = int(valor_str)
    if valor < minimo or (maximo is not None and valor > maximo):
        if maximo is not None:
            print(f"El valor debe estar entre {minimo} y {maximo}.")
        else:
            print(f"El valor debe ser mayor o igual a {minimo}.")
        return None
    return valor


def _solicitar_texto_no_vacio(mensaje: str) -> str | None:
    texto = input(mensaje).strip()
    if not texto:
        print("El campo no puede quedar vacío.")
        return None
    return texto


def ui_listar_posts() -> None:
    try:
        codigo, posts = obtener_posts()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "userId", "Título"]
        for post in posts[:20]:
            titulo = str(post.get("title", ""))
            if len(titulo) > 60:
                titulo = titulo[:57] + "..."
            tabla.add_row([post.get("id"), post.get("userId"), titulo])
        print(f"\n[HTTP {codigo}] Total de publicaciones obtenidas: {len(posts)} (mostrando hasta 20):")
        print(tabla)
    except Exception as exc:
        print(f"Error al listar posts: {exc}")


def ui_obtener_post_por_id() -> None:
    post_id = _solicitar_entero_en_rango("Ingresa el ID del post (1-100): ", 1, 100)
    if post_id is None:
        return
    try:
        codigo, post = obtener_post_por_id(post_id)
        tabla = PrettyTable()
        tabla.field_names = ["Campo", "Valor"]
        if isinstance(post, dict):
            tabla.add_row(["id", post.get("id")])
            tabla.add_row(["userId", post.get("userId")])
            tabla.add_row(["title", post.get("title")])
            tabla.add_row(["body", post.get("body")])
        print(f"\n[HTTP {codigo}] Detalle del post:")
        print(tabla)
    except Exception as exc:
        print(f"Error al consultar post por ID: {exc}")


def ui_crear_post() -> None:
    user_id = _solicitar_entero_en_rango("Ingresa userId (>= 1): ", 1)
    if user_id is None:
        return
    title = _solicitar_texto_no_vacio("Ingresa el título: ")
    if title is None:
        return
    body = _solicitar_texto_no_vacio("Ingresa el contenido (body): ")
    if body is None:
        return
    try:
        codigo, creado = crear_post(user_id, title, body)
        print(f"\n[HTTP {codigo}] Publicación creada (respuesta de prueba):")
        print(creado)
    except Exception as exc:
        print(f"Error al crear post: {exc}")


def ui_actualizar_post() -> None:
    post_id = _solicitar_entero_en_rango("Ingresa el ID del post a actualizar (1-100): ", 1, 100)
    if post_id is None:
        return
    user_id = _solicitar_entero_en_rango("Ingresa userId (>= 1): ", 1)
    if user_id is None:
        return
    title = _solicitar_texto_no_vacio("Ingresa el nuevo título: ")
    if title is None:
        return
    body = _solicitar_texto_no_vacio("Ingresa el nuevo contenido (body): ")
    if body is None:
        return
    try:
        codigo, actualizado = actualizar_post(post_id, user_id, title, body)
        print(f"\n[HTTP {codigo}] Publicación actualizada (respuesta de prueba):")
        print(actualizado)
    except Exception as exc:
        print(f"Error al actualizar post: {exc}")


def ui_eliminar_post() -> None:
    post_id = _solicitar_entero_en_rango("Ingresa el ID del post a eliminar (1-100): ", 1, 100)
    if post_id is None:
        return
    try:
        codigo, eliminado = eliminar_post(post_id)
        print(f"\n[HTTP {codigo}] Publicación eliminada (respuesta de prueba):")
        print(eliminado)
    except Exception as exc:
        print(f"Error al eliminar post: {exc}")
