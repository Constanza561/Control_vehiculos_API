import requests
from auxiliares.urls import URLS

TIMEOUT = 10


def _validar_2xx(respuesta: requests.Response) -> None:
    if not (200 <= respuesta.status_code < 300):
        raise RuntimeError(f"Error HTTP {respuesta.status_code}: {respuesta.text}")


def obtener_photos() -> tuple[int, list[dict]]:
    r = requests.get(URLS["photos"], timeout=TIMEOUT)
    _validar_2xx(r)
    datos = r.json()
    return r.status_code, datos if isinstance(datos, list) else []


def obtener_photo_por_id(photo_id: int) -> tuple[int, dict]:
    r = requests.get(f"{URLS['photos']}/{photo_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def crear_photo(album_id: int, title: str, url: str, thumbnail_url: str) -> tuple[int, dict]:
    payload = {"albumId": album_id, "title": title, "url": url, "thumbnailUrl": thumbnail_url}
    r = requests.post(URLS["photos"], json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def actualizar_photo(photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str) -> tuple[int, dict]:
    payload = {
        "id": photo_id,
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    r = requests.put(f"{URLS['photos']}/{photo_id}", json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def eliminar_photo(photo_id: int) -> tuple[int, dict]:
    r = requests.delete(f"{URLS['photos']}/{photo_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    try:
        cuerpo = r.json()
    except ValueError:
        cuerpo = {}
    return r.status_code, cuerpo if isinstance(cuerpo, dict) else {}
