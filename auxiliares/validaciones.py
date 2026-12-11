import re
from itertools import cycle


ROLES_USUARIO = ("ADMINISTRADOR", "OPERADOR")


def texto_obligatorio(valor, nombre):
    texto = str(valor).strip()
    if not texto:
        raise ValueError(f"{nombre} es obligatorio.")
    return texto


def entero_positivo(valor, nombre, permitir_cero=False):
    try:
        numero = int(valor)
    except (TypeError, ValueError) as error:
        raise ValueError(f"{nombre} debe ser un número entero.") from error

    minimo = 0 if permitir_cero else 1
    if numero < minimo:
        raise ValueError(f"{nombre} debe ser igual o mayor que {minimo}.")
    return numero


def normalizar_patente(valor):
    patente = re.sub(r"[^A-Za-z0-9]", "", str(valor)).upper()
    if not 5 <= len(patente) <= 10:
        raise ValueError(
            "La patente debe contener entre 5 y 10 caracteres alfanuméricos."
        )
    return patente


def normalizar_vin(valor):
    vin = re.sub(r"\s+", "", str(valor)).upper()
    if len(vin) != 17 or not re.fullmatch(r"[A-HJ-NPR-Z0-9]{17}", vin):
        raise ValueError("El VIN debe tener 17 caracteres y no incluir I, O ni Q.")
    return vin


def validar_anio(valor):
    anio = entero_positivo(valor, "Año")
    if not 1950 <= anio <= 2100:
        raise ValueError("El año debe estar entre 1950 y 2100.")
    return anio


def validar_rut(valor):
    """Valida el RUT chileno y lo devuelve formateado con puntos y guion."""
    rut = str(valor).strip().upper()
    if not rut:
        raise ValueError("El RUT es obligatorio.")

    if not re.fullmatch(r"\d{1,2}(?:\.?\d{3})*-?[0-9K]", rut):
        raise ValueError("El RUT debe tener el formato 12.345.678-5.")

    rut_sin_formato = rut.replace(".", "").replace("-", "")
    numero = rut_sin_formato[:-1]
    digito_ingresado = rut_sin_formato[-1]
    suma = sum(
        int(digito) * multiplicador
        for digito, multiplicador in zip(
            reversed(numero),
            cycle((2, 3, 4, 5, 6, 7)),
        )
    )
    resto = 11 - (suma % 11)
    digito_calculado = {11: "0", 10: "K"}.get(resto, str(resto))

    if digito_ingresado != digito_calculado:
        raise ValueError("El dígito verificador del RUT no es correcto.")

    numero_formateado = f"{int(numero):,}".replace(",", ".")
    return f"{numero_formateado}-{digito_calculado}"


def validar_correo(valor):
    """Valida y normaliza un correo para guardarlo en minúsculas."""
    correo = str(valor).strip().lower()
    patron = (
        r"^[a-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
        r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
        r"[a-z]{2,63}$"
    )
    if len(correo) > 120 or not re.fullmatch(patron, correo):
        raise ValueError("Ingrese un correo con formato nombre@dominio.cl.")
    parte_local = correo.split("@", maxsplit=1)[0]
    if ".." in correo or parte_local.startswith(".") or parte_local.endswith("."):
        raise ValueError("Revise los puntos de la dirección de correo.")
    return correo


def validar_contrasenia(valor):
    """Valida reglas mínimas y el límite de 72 bytes de bcrypt."""
    contrasenia = str(valor)
    largo_bytes = len(contrasenia.encode("utf-8"))
    if not 8 <= len(contrasenia) <= 72 or largo_bytes > 72:
        raise ValueError(
            "La contraseña debe tener entre 8 y 72 caracteres UTF-8."
        )
    if not any(caracter.islower() for caracter in contrasenia):
        raise ValueError("La contraseña debe incluir al menos una minúscula.")
    if not any(caracter.isupper() for caracter in contrasenia):
        raise ValueError("La contraseña debe incluir al menos una mayúscula.")
    if not any(caracter.isdigit() for caracter in contrasenia):
        raise ValueError("La contraseña debe incluir al menos un número.")
    if not any(not caracter.isalnum() for caracter in contrasenia):
        raise ValueError("La contraseña debe incluir al menos un carácter especial.")
    return contrasenia


def validar_rol(valor):
    rol = texto_obligatorio(valor, "Rol").upper()
    if rol not in ROLES_USUARIO:
        raise ValueError("El rol debe ser ADMINISTRADOR u OPERADOR.")
    return rol
