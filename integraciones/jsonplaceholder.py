from typing import Any

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


class JsonPlaceholderError(RuntimeError):
    """Error controlado al comunicarse con la API de ejemplo del docente."""


def _solicitar(metodo: str, recurso: str, **kwargs: Any) -> Any:
    try:
        respuesta = requests.request(
            metodo,
            f"{BASE_URL}/{recurso.lstrip('/')}",
            timeout=TIMEOUT,
            **kwargs,
        )
        respuesta.raise_for_status()
        return respuesta.json() if respuesta.content else None
    except requests.RequestException as error:
        raise JsonPlaceholderError(
            f"No fue posible comunicarse con JsonPlaceholder: {error}"
        ) from error


def listar_posts() -> list[dict]:
    return _solicitar("GET", "posts")


def obtener_post(id_post: int) -> dict:
    return _solicitar("GET", f"posts/{id_post}")


def crear_post(user_id: int, title: str, body: str) -> dict:
    return _solicitar(
        "POST",
        "posts",
        json={"userId": user_id, "title": title, "body": body},
    )


def actualizar_post(id_post: int, user_id: int, title: str, body: str) -> dict:
    return _solicitar(
        "PUT",
        f"posts/{id_post}",
        json={"id": id_post, "userId": user_id, "title": title, "body": body},
    )


def eliminar_post(id_post: int) -> None:
    _solicitar("DELETE", f"posts/{id_post}")
