import requests
from auxiliares.urls import URLS

TIMEOUT = 10


def _validar_2xx(respuesta: requests.Response) -> None:
    if not (200 <= respuesta.status_code < 300):
        raise RuntimeError(f"Error HTTP {respuesta.status_code}: {respuesta.text}")


def obtener_comments() -> tuple[int, list[dict]]:
    r = requests.get(URLS["comments"], timeout=TIMEOUT)
    _validar_2xx(r)
    datos = r.json()
    return r.status_code, datos if isinstance(datos, list) else []


def obtener_comment_por_id(comment_id: int) -> tuple[int, dict]:
    r = requests.get(f"{URLS['comments']}/{comment_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def crear_comment(post_id: int, name: str, email: str, body: str) -> tuple[int, dict]:
    payload = {"postId": post_id, "name": name, "email": email, "body": body}
    r = requests.post(URLS["comments"], json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def actualizar_comment(comment_id: int, post_id: int, name: str, email: str, body: str) -> tuple[int, dict]:
    payload = {"id": comment_id, "postId": post_id, "name": name, "email": email, "body": body}
    r = requests.put(f"{URLS['comments']}/{comment_id}", json=payload, timeout=TIMEOUT)
    _validar_2xx(r)
    return r.status_code, r.json()


def eliminar_comment(comment_id: int) -> tuple[int, dict]:
    r = requests.delete(f"{URLS['comments']}/{comment_id}", timeout=TIMEOUT)
    _validar_2xx(r)
    try:
        cuerpo = r.json()
    except ValueError:
        cuerpo = {}
    return r.status_code, cuerpo if isinstance(cuerpo, dict) else {}
