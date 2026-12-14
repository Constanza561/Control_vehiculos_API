from prettytable import PrettyTable
from negocio.negocio_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todo_por_id,
    obtener_todos,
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


def _solicitar_booleano(mensaje: str) -> bool | None:
    raw = input(mensaje).strip().lower()
    if raw in {"s", "si", "sí", "true", "1"}:
        return True
    if raw in {"n", "no", "false", "0"}:
        return False
    print("Entrada inválida: responde 's' (True) o 'n' (False).")
    return None


def ui_listar_todos() -> None:
    try:
        codigo, items = obtener_todos()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "userId", "Título", "Completado"]
        for item in items[:20]:
            titulo = str(item.get("title", ""))
            if len(titulo) > 50:
                titulo = titulo[:47] + "..."
            tabla.add_row([item.get("id"), item.get("userId"), titulo, bool(item.get("completed"))])
        print(f"\n[HTTP {codigo}] Total todos: {len(items)} (mostrando hasta 20):")
        print(tabla)
    except Exception as exc:
        print(f"Error al listar todos: {exc}")


def ui_obtener_todo_por_id() -> None:
    todo_id = _entero_minimo("Ingresa el ID del todo (>= 1): ", 1)
    if todo_id is None:
        return
    try:
        codigo, item = obtener_todo_por_id(todo_id)
        tabla = PrettyTable()
        tabla.field_names = ["Campo", "Valor"]
        for clave in ("id", "userId", "title", "completed"):
            tabla.add_row([clave, item.get(clave)])
        print(f"\n[HTTP {codigo}] Detalle del todo:")
        print(tabla)
    except Exception as exc:
        print(f"Error al consultar todo por ID: {exc}")


def ui_crear_todo() -> None:
    user_id = _entero_minimo("Ingresa userId (>= 1): ", 1)
    title = _texto_no_vacio("Ingresa title: ")
    completed = _solicitar_booleano("¿Está completado? (s/n): ")
    if None in (user_id, title, completed):
        return
    try:
        codigo, creado = crear_todo(user_id, title, completed)
        print(f"\n[HTTP {codigo}] Todo creado (prueba):")
        print(creado)
    except Exception as exc:
        print(f"Error al crear todo: {exc}")


def ui_actualizar_todo() -> None:
    todo_id = _entero_minimo("Ingresa el ID del todo a actualizar (>= 1): ", 1)
    user_id = _entero_minimo("Ingresa userId (>= 1): ", 1)
    title = _texto_no_vacio("Ingresa nuevo title: ")
    completed = _solicitar_booleano("¿Está completado? (s/n): ")
    if None in (todo_id, user_id, title, completed):
        return
    try:
        codigo, actualizado = actualizar_todo(todo_id, user_id, title, completed)
        print(f"\n[HTTP {codigo}] Todo actualizado (prueba):")
        print(actualizado)
    except Exception as exc:
        print(f"Error al actualizar todo: {exc}")


def ui_eliminar_todo() -> None:
    todo_id = _entero_minimo("Ingresa el ID del todo a eliminar (>= 1): ", 1)
    if todo_id is None:
        return
    try:
        codigo, eliminado = eliminar_todo(todo_id)
        print(f"\n[HTTP {codigo}] Todo eliminado (prueba):")
        print(eliminado)
    except Exception as exc:
        print(f"Error al eliminar todo: {exc}")
