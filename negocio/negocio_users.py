import requests
from auxiliares.urls import URLS

TIMEOUT = 10


def _validar_2xx(respuesta: requests.Response) -> None:
    if not (200 <= respuesta.status_code < 300):
        raise RuntimeError(f"Error HTTP {respuesta.status_code}: {respuesta.text}")


def obtener_users() -> tuple[int, list[dict]]:
    r = requests.get(URLS["users"], timeout=TIMEOUT)
    _validar_2xx(r)
    datos = r.json()
    return r.status_code, datos if isinstance(datos, list) else []


def obtener_user_por_id(user_id: int) -> tuple[int, dict]:
    r = requests.get(f"{URLS['users']}/{user_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def crear_user(
    name: str,
    username: str,
    email: str,
    phone: str,
    website: str,
    address: dict | None = None,
    company: dict | None = None,
) -> tuple[int, dict]:
    payload = {
        "name": name,
        "username": username,
        "email": email,
        "address": address or {},
        "phone": phone,
        "website": website,
        "company": company or {},
    }
    r = requests.post(URLS["users"], json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def actualizar_user(
    user_id: int,
    name: str,
    username: str,
    email: str,
    phone: str,
    website: str,
    address: dict | None = None,
    company: dict | None = None,
) -> tuple[int, dict]:
    payload = {
        "id": user_id,
        "name": name,
        "username": username,
        "email": email,
        "address": address or {},
        "phone": phone,
        "website": website,
        "company": company or {},
    }
    r = requests.put(f"{URLS['users']}/{user_id}", json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def eliminar_user(user_id: int) -> tuple[int, dict]:
    r = requests.delete(f"{URLS['users']}/{user_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    try:
        cuerpo = r.json()
    except ValueError:
        cuerpo = {}
    return r.status_code, cuerpo if isinstance(cuerpo, dict) else {}
