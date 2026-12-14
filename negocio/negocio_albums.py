import requests
from auxiliares.urls import URLS

TIMEOUT = 10


def _validar_2xx(respuesta: requests.Response) -> None:
    if not (200 <= respuesta.status_code < 300):
        raise RuntimeError(f"Error HTTP {respuesta.status_code}: {respuesta.text}")


def obtener_albums() -> tuple[int, list[dict]]:
    r = requests.get(URLS["albums"], timeout=TIMEOUT)
    _validar_2xx(r)
    datos = r.json()
    return r.status_code, datos if isinstance(datos, list) else []


def obtener_album_por_id(album_id: int) -> tuple[int, dict]:
    r = requests.get(f"{URLS['albums']}/{album_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def crear_album(user_id: int, title: str) -> tuple[int, dict]:
    payload = {"userId": user_id, "title": title}
    r = requests.post(URLS["albums"], json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def actualizar_album(album_id: int, user_id: int, title: str) -> tuple[int, dict]:
    payload = {"id": album_id, "userId": user_id, "title": title}
    r = requests.put(f"{URLS['albums']}/{album_id}", json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def eliminar_album(album_id: int) -> tuple[int, dict]:
    r = requests.delete(f"{URLS['albums']}/{album_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    try:
        cuerpo = r.json()
    except ValueError:
        cuerpo = {}
    return r.status_code, cuerpo if isinstance(cuerpo, dict) else {}
