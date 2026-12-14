import requests
from auxiliares.urls import URLS

TIMEOUT = 10


def _validar_2xx(respuesta: requests.Response) -> None:
    if not (200 <= respuesta.status_code < 300):
        raise RuntimeError(f"Error HTTP {respuesta.status_code}: {respuesta.text}")


def obtener_todos() -> tuple[int, list[dict]]:
    r = requests.get(URLS["todos"], timeout=TIMEOUT)
    _validar_2xx(r)
    datos = r.json()
    return r.status_code, datos if isinstance(datos, list) else []


def obtener_todo_por_id(todo_id: int) -> tuple[int, dict]:
    r = requests.get(f"{URLS['todos']}/{todo_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def crear_todo(user_id: int, title: str, completed: bool) -> tuple[int, dict]:
    payload = {"userId": user_id, "title": title, "completed": bool(completed)}
    r = requests.post(URLS["todos"], json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def actualizar_todo(todo_id: int, user_id: int, title: str, completed: bool) -> tuple[int, dict]:
    payload = {"id": todo_id, "userId": user_id, "title": title, "completed": bool(completed)}
    r = requests.put(f"{URLS['todos']}/{todo_id}", json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def eliminar_todo(todo_id: int) -> tuple[int, dict]:
    r = requests.delete(f"{URLS['todos']}/{todo_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    try:
        cuerpo = r.json()
    except ValueError:
        cuerpo = {}
    return r.status_code, cuerpo if isinstance(cuerpo, dict) else {}
