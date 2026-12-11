"""Punto de importación único para los modelos de la guía docente."""
from datos.modelos.jsonplaceholder_models import (
    Address,
    Album,
    Comment,
    Company,
    Geo,
    Photo,
    Post,
    Todo,
    User,
    JSONPLACEHOLDER_MODELOS,
)

__all__ = [
    "Address", "Album", "Comment", "Company", "Geo", "Photo", "Post",
    "Todo", "User", "JSONPLACEHOLDER_MODELOS",
]
