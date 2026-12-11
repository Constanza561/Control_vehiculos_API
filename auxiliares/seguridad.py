import hashlib
import hmac
import secrets

import bcrypt


_ALGORITMO_ANTERIOR = "pbkdf2_sha256"
_ITERACIONES_ANTERIORES = 600_000
_LONGITUD_SAL_ANTERIOR = 16


def crear_hash_contrasenia(contrasenia):
    """Crea un hash bcrypt con una sal aleatoria; no cifra la contraseña."""
    if not isinstance(contrasenia, str) or not contrasenia:
        raise ValueError("La contraseña no puede estar vacía.")

    contrasenia_bytes = contrasenia.encode("utf-8")
    if len(contrasenia_bytes) > 72:
        raise ValueError("La contraseña supera el máximo de 72 bytes de bcrypt.")

    return bcrypt.hashpw(
        contrasenia_bytes,
        bcrypt.gensalt(rounds=12),
    ).decode("utf-8")


def _verificar_hash_anterior(contrasenia, hash_guardado):
    try:
        algoritmo, iteraciones_texto, sal_hex, resultado_hex = (
            hash_guardado.split("$")
        )
        iteraciones = int(iteraciones_texto)
        sal = bytes.fromhex(sal_hex)
        resultado_esperado = bytes.fromhex(resultado_hex)
    except (AttributeError, TypeError, ValueError):
        return False

    if algoritmo != _ALGORITMO_ANTERIOR:
        return False
    if not 100_000 <= iteraciones <= 2_000_000:
        return False
    if len(sal) != _LONGITUD_SAL_ANTERIOR:
        return False
    if len(resultado_esperado) != 32:
        return False

    resultado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasenia.encode("utf-8"),
        sal,
        iteraciones,
    )
    return hmac.compare_digest(resultado, resultado_esperado)


def verificar_contrasenia(contrasenia, hash_guardado):
    """Verifica hashes bcrypt actuales y PBKDF2 de versiones anteriores."""
    if not isinstance(contrasenia, str) or not isinstance(hash_guardado, str):
        return False

    contrasenia_bytes = contrasenia.encode("utf-8")
    if len(contrasenia_bytes) > 72:
        return False

    if hash_guardado.startswith(("$2a$", "$2b$", "$2y$")):
        try:
            return bcrypt.checkpw(
                contrasenia_bytes,
                hash_guardado.encode("utf-8"),
            )
        except (ValueError, TypeError):
            return False

    return _verificar_hash_anterior(contrasenia, hash_guardado)


def hash_necesita_actualizacion(hash_guardado):
    """Indica si el registro debe migrarse a bcrypt después de autenticar."""
    return not (
        isinstance(hash_guardado, str)
        and hash_guardado.startswith(("$2a$", "$2b$", "$2y$"))
    )
