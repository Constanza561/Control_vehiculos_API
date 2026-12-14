from prettytable import PrettyTable
from negocio.negocio_users import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_user_por_id,
    obtener_users,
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


def _resumen_direccion(address: object) -> str:
    if not isinstance(address, dict):
        return str(address)
    city = address.get("city", "")
    street = address.get("street", "")
    return f"{street}, {city}".strip(", ")


def _resumen_empresa(company: object) -> str:
    if not isinstance(company, dict):
        return str(company)
    return str(company.get("name", ""))


def ui_listar_users() -> None:
    try:
        codigo, items = obtener_users()
        tabla = PrettyTable()
        tabla.field_names = ["ID", "Nombre", "Usuario", "Email", "Ciudad", "Empresa"]
        for item in items:
            tabla.add_row(
                [
                    item.get("id"),
                    item.get("name"),
                    item.get("username"),
                    item.get("email"),
                    _resumen_direccion(item.get("address")),
                    _resumen_empresa(item.get("company")),
                ]
            )
        print(f"\n[HTTP {codigo}] Total usuarios: {len(items)}:")
        print(tabla)
    except Exception as exc:
        print(f"Error al listar users: {exc}")


def ui_obtener_user_por_id() -> None:
    user_id = _entero_minimo("Ingresa el ID del user (1-10): ", 1)
    if user_id is None:
        return
    try:
        codigo, item = obtener_user_por_id(user_id)
        tabla = PrettyTable()
        tabla.field_names = ["Campo", "Valor"]
        for clave in ("id", "name", "username", "email", "address", "phone", "website", "company"):
            tabla.add_row([clave, item.get(clave)])
        print(f"\n[HTTP {codigo}] Detalle del user:")
        print(tabla)
    except Exception as exc:
        print(f"Error al consultar user por ID: {exc}")


def ui_crear_user() -> None:
    name = _texto_no_vacio("Ingresa name: ")
    username = _texto_no_vacio("Ingresa username: ")
    email = _texto_no_vacio("Ingresa email: ")
    phone = _texto_no_vacio("Ingresa phone: ")
    website = _texto_no_vacio("Ingresa website: ")
    city = _texto_no_vacio("Ingresa city (address): ")
    company_name = _texto_no_vacio("Ingresa nombre de company: ")
    if None in (name, username, email, phone, website, city, company_name):
        return
    address = {"city": city}
    company = {"name": company_name}
    try:
        codigo, creado = crear_user(name, username, email, phone, website, address, company)
        print(f"\n[HTTP {codigo}] User creado (prueba):")
        print(creado)
    except Exception as exc:
        print(f"Error al crear user: {exc}")


def ui_actualizar_user() -> None:
    user_id = _entero_minimo("Ingresa el ID del user a actualizar (>= 1): ", 1)
    if user_id is None:
        return
    name = _texto_no_vacio("Ingresa nuevo name: ")
    username = _texto_no_vacio("Ingresa nuevo username: ")
    email = _texto_no_vacio("Ingresa nuevo email: ")
    phone = _texto_no_vacio("Ingresa nuevo phone: ")
    website = _texto_no_vacio("Ingresa nuevo website: ")
    city = _texto_no_vacio("Ingresa nueva city (address): ")
    company_name = _texto_no_vacio("Ingresa nuevo nombre de company: ")
    if None in (name, username, email, phone, website, city, company_name):
        return
    address = {"city": city}
    company = {"name": company_name}
    try:
        codigo, actualizado = actualizar_user(
            user_id, name, username, email, phone, website, address, company
        )
        print(f"\n[HTTP {codigo}] User actualizado (prueba):")
        print(actualizado)
    except Exception as exc:
        print(f"Error al actualizar user: {exc}")


def ui_eliminar_user() -> None:
    user_id = _entero_minimo("Ingresa el ID del user a eliminar (>= 1): ", 1)
    if user_id is None:
        return
    try:
        codigo, eliminado = eliminar_user(user_id)
        print(f"\n[HTTP {codigo}] User eliminado (prueba):")
        print(eliminado)
    except Exception as exc:
        print(f"Error al eliminar user: {exc}")
