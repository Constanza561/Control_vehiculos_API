"""Conexión independiente para el esquema relacional de JsonPlaceholder."""

from decouple import config
from peewee import MySQLDatabase


base_datos_jsonplaceholder = None


def conectar_jsonplaceholder():
    """Crea la conexión del esquema de la guía sin mezclarla con el taller."""
    global base_datos_jsonplaceholder
    if base_datos_jsonplaceholder is None:
        base_datos_jsonplaceholder = MySQLDatabase(
            config("JSON_DB_NAME", default="jsonplaceholder"),
            host=config("JSON_DB_HOST", default=None),
            port=config("JSON_DB_PORT", default=3306, cast=int),
            user=config("JSON_DB_USER", default=None),
            password=config("JSON_DB_PASSWORD", default=None),
            charset=config("DB_CHARSET", default="utf8mb4"),
        )
    return base_datos_jsonplaceholder
