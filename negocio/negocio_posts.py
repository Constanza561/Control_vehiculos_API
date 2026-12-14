import requests
from auxiliares.urls import URLS

TIMEOUT = 10


def _validar_respuesta_2xx(respuesta: requests.Response) -> None:
    if not (200 <= respuesta.status_code < 300):
        raise RuntimeError(
            f"Error HTTP {respuesta.status_code} al consultar la API: {respuesta.text}"
        )


def obtener_posts() -> tuple[int, list[dict]]:
    respuesta = requests.get(URLS["posts"], timeout=TIMEOUT)
    _validar_respuesta_2xx(respuesta)
    datos = respuesta.json()
    return respuesta.status_code, datos if isinstance(datos, list) else []


def obtener_post_por_id(post_id: int) -> tuple[int, dict | None]:
    url = f"{URLS['posts']}/{post_id}"
    respuesta = requests.get(url, timeout=TIMEOUT)
    _validar_respuesta_2xx(respuesta)
    return respuesta.status_code, respuesta.json()


def crear_post(user_id: int, title: str, body: str) -> tuple[int, dict]:
    payload = {"userId": user_id, "title": title, "body": body}
    respuesta = requests.post(URLS["posts"], json=payload, timeout=TIMEOUT)
    _validar_respuesta_2xx(respuesta)
    return respuesta.status_code, respuesta.json()


def actualizar_post(post_id: int, user_id: int, title: str, body: str) -> tuple[int, dict]:
    url = f"{URLS['posts']}/{post_id}"
    payload = {"id": post_id, "userId": user_id, "title": title, "body": body}
    respuesta = requests.put(url, json=payload, timeout=TIMEOUT)
    _validar_respuesta_2xx(respuesta)
    return respuesta.status_code, respuesta.json()


def eliminar_post(post_id: int) -> tuple[int, dict]:
    url = f"{URLS['posts']}/{post_id}"
    respuesta = requests.delete(url, timeout=TIMEOUT)
    _validar_respuesta_2xx(respuesta)
    try:
        cuerpo = respuesta.json()
    except ValueError:
        cuerpo = {}
    return respuesta.status_code, cuerpo if isinstance(cuerpo, dict) else {}
