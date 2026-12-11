from fastapi.testclient import TestClient

from api.app import app


cliente = TestClient(app)


def test_api_informa_salud():
    respuesta = cliente.get("/api/v1/salud")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "ok"


def test_api_expone_documentacion_openapi():
    respuesta = cliente.get("/openapi.json")
    assert respuesta.status_code == 200
    documento = respuesta.json()
    assert documento["info"]["title"] == "Control de Vehículos API"
    assert "/api/v1/vehiculos" in documento["paths"]
    assert "/api/v1/mantenciones" in documento["paths"]


def test_api_rechaza_vehiculo_con_vin_invalido():
    respuesta = cliente.post(
        "/api/v1/vehiculos",
        json={
            "patente": "ABCD12",
            "vin": "VIN-CORTO",
            "propietario_id": 1,
            "tipo_vehiculo_id": 1,
            "modelo_id": 1,
            "anio": 2020,
            "color": "Blanco",
            "kilometraje": 0,
        },
    )
    assert respuesta.status_code == 422


def test_jsonplaceholder_expone_get_post_put_delete(monkeypatch):
    import api.routes as rutas

    monkeypatch.setattr(rutas.jsonplaceholder, "listar_posts", lambda: [{"id": 1}])
    monkeypatch.setattr(rutas.jsonplaceholder, "crear_post", lambda **kwargs: {"id": 101, **kwargs})
    monkeypatch.setattr(rutas.jsonplaceholder, "actualizar_post", lambda **kwargs: kwargs)
    monkeypatch.setattr(rutas.jsonplaceholder, "eliminar_post", lambda id_post: None)

    assert cliente.get("/api/v1/jsonplaceholder/posts").status_code == 200
    assert cliente.post(
        "/api/v1/jsonplaceholder/posts",
        json={"userId": 1, "title": "Nuevo", "body": "Contenido"},
    ).status_code == 201
    assert cliente.put(
        "/api/v1/jsonplaceholder/posts/1",
        json={"id": 1, "userId": 1, "title": "Editado", "body": "Contenido"},
    ).status_code == 200
    assert cliente.delete("/api/v1/jsonplaceholder/posts/1").status_code == 204


def test_modelos_de_guia_jsonplaceholder_estan_disponibles():
    from datos.modelos.address import Address
    from datos.modelos.album import Album
    from datos.modelos.comment import Comment
    from datos.modelos.company import Company
    from datos.modelos.geo import Geo
    from datos.modelos.photo import Photo
    from datos.modelos.post import Post
    from datos.modelos.todo import Todo
    from datos.modelos.user import User

    modelos = [Address, Album, Comment, Company, Geo, Photo, Post, Todo, User]
    assert [modelo.__name__ for modelo in modelos] == [
        "Address", "Album", "Comment", "Company", "Geo", "Photo", "Post", "Todo", "User"
    ]
