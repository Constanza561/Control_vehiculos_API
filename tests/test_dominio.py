from decimal import Decimal

import pytest

from auxiliares.seguridad import (
    crear_hash_contrasenia,
    verificar_contrasenia,
)
from auxiliares.validaciones import (
    validar_contrasenia,
    validar_correo,
    validar_rut,
)
from datos.auxiliar import (
    normalizar_patente,
    normalizar_vin,
    validar_anio,
)
from datos.modelos.models import (
    BaseModel,
    Mantencion,
    MantencionRepuesto,
    Marca,
    Mecanico,
    ModeloVehiculo,
    Propietario,
    Repuesto,
    Taller,
    TipoMantencion,
    TipoVehiculo,
    Usuario,
    Vehiculo,
)
from negocio import negocio_usuarios
from negocio.trabajos import MantencionPreventiva, Reparacion, TrabajoMantencion


CLASES_DEL_DOMINIO = [
    BaseModel,
    Usuario,
    Propietario,
    Marca,
    ModeloVehiculo,
    TipoVehiculo,
    Vehiculo,
    Taller,
    Mecanico,
    TipoMantencion,
    Mantencion,
    Repuesto,
    MantencionRepuesto,
    TrabajoMantencion,
    MantencionPreventiva,
    Reparacion,
]


def contar_metodos_propios(clase):
    return sum(
        callable(valor)
        for nombre, valor in clase.__dict__.items()
        if not nombre.startswith("__")
    )


def test_cada_clase_del_dominio_declara_al_menos_cuatro_metodos():
    for clase in CLASES_DEL_DOMINIO:
        assert contar_metodos_propios(clase) >= 4, clase.__name__


def test_normaliza_patente():
    assert normalizar_patente("ab-cd12") == "ABCD12"


def test_rechaza_vin_con_longitud_incorrecta():
    with pytest.raises(ValueError):
        normalizar_vin("VIN-CORTO")


def test_rechaza_anio_fuera_del_rango():
    with pytest.raises(ValueError):
        validar_anio(1940)


def test_valida_rut_y_lo_normaliza():
    assert validar_rut("12345678-5") == "12.345.678-5"


def test_rechaza_rut_con_digito_verificador_incorrecto():
    with pytest.raises(ValueError):
        validar_rut("12.345.678-9")


def test_valida_y_normaliza_correo():
    assert validar_correo("  Persona@Ejemplo.CL ") == "persona@ejemplo.cl"


def test_rechaza_correo_invalido():
    with pytest.raises(ValueError):
        validar_correo("persona@@ejemplo")


def test_valida_reglas_de_contrasenia():
    assert validar_contrasenia("ClaveSegura9!") == "ClaveSegura9!"


def test_hash_de_contrasenia_es_distinto_y_verificable():
    contrasenia = "ClaveSegura9!"
    hash_uno = crear_hash_contrasenia(contrasenia)
    hash_dos = crear_hash_contrasenia(contrasenia)

    assert hash_uno != contrasenia
    assert hash_uno != hash_dos
    assert verificar_contrasenia(contrasenia, hash_uno) is True
    assert verificar_contrasenia("ClaveIncorrecta9!", hash_uno) is False


def test_servicio_usuario_normaliza_y_entrega_hash_al_repositorio(monkeypatch):
    recibidos = []

    def guardar_usuario(usuario):
        recibidos.append(usuario)
        usuario.id_usuario = 7
        return usuario

    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "guardar_usuario",
        guardar_usuario,
    )
    administrador = Usuario(
        id_usuario=1,
        rut="12.345.678-5",
        nombre="Administradora",
        correo="admin@ejemplo.cl",
        password_hash="hash-no-usado",
        rol="ADMINISTRADOR",
        habilitado=True,
    )
    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "obtener_usuario_por_id",
        lambda id_usuario: administrador,
    )
    usuario = negocio_usuarios.crear_usuario(
        {
            "rut": "12345678-5",
            "nombre": "  Persona Demo  ",
            "correo": "PERSONA@EJEMPLO.CL",
            "contrasenia": "ClaveSegura9!",
        },
        administrador,
    )

    assert usuario.id_usuario == 7
    assert usuario.rut == "12.345.678-5"
    assert usuario.nombre == "Persona Demo"
    assert usuario.correo == "persona@ejemplo.cl"
    assert recibidos[0].password_hash != "ClaveSegura9!"
    assert verificar_contrasenia("ClaveSegura9!", recibidos[0].password_hash)


def test_usuario_declara_al_menos_cuatro_metodos_propios():
    assert contar_metodos_propios(Usuario) >= 4


def test_polimorfismo_calcula_costos_por_tipo_de_trabajo():
    preventiva = MantencionPreventiva(50000, 15000)
    reparacion = Reparacion(50000, 15000, 10000)

    assert preventiva.calcular_costo() == Decimal("65000")
    assert reparacion.calcular_costo() == Decimal("75000")
    assert preventiva.requiere_diagnostico() is False
    assert reparacion.requiere_diagnostico() is True


def test_no_acepta_costos_negativos():
    with pytest.raises(ValueError):
        MantencionPreventiva(-1, 0)


def test_hash_bcrypt_y_contrasenia_incorrecta():
    contrasenia = "ClaveSegura9!"
    hash_guardado = crear_hash_contrasenia(contrasenia)
    assert hash_guardado.startswith("$2b$")
    assert verificar_contrasenia(contrasenia, hash_guardado) is True
    assert verificar_contrasenia("OtraClave9!", hash_guardado) is False


def test_rechaza_contrasenia_mas_larga_que_limite_bcrypt():
    with pytest.raises(ValueError):
        validar_contrasenia("A1!" + "x" * 70)


def test_valida_rol_y_rechaza_rol_desconocido():
    from auxiliares.validaciones import validar_rol

    assert validar_rol("administrador") == "ADMINISTRADOR"
    with pytest.raises(ValueError):
        validar_rol("SUPERUSUARIO")


def test_login_busca_usuario_por_correo_y_actualiza_hash_antiguo(monkeypatch):
    import hashlib
    import secrets

    sal = secrets.token_bytes(16)
    contrasenia = "ClaveSegura9!"
    resultado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasenia.encode("utf-8"),
        sal,
        600_000,
    )
    hash_anterior = "$".join(
        ("pbkdf2_sha256", "600000", sal.hex(), resultado.hex())
    )
    usuario = Usuario(
        id_usuario=5,
        rut="12.345.678-5",
        nombre="Cuenta Demo",
        correo="cuenta@ejemplo.cl",
        password_hash=hash_anterior,
        rol="OPERADOR",
        habilitado=True,
    )
    encontrado = []
    actualizados = []

    def buscar(correo):
        encontrado.append(correo)
        return usuario

    def actualizar(usuario_recibido):
        actualizados.append(usuario_recibido.password_hash)
        return usuario_recibido

    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "obtener_usuario_por_correo",
        buscar,
    )
    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "actualizar_usuario",
        actualizar,
    )

    sesion = negocio_usuarios.autenticar(
        "CUENTA@EJEMPLO.CL",
        contrasenia,
    )

    assert sesion is usuario
    assert encontrado == ["cuenta@ejemplo.cl"]
    assert actualizados[0].startswith("$2b$")
    assert verificar_contrasenia(contrasenia, actualizados[0])


def test_login_rechaza_usuario_deshabilitado(monkeypatch):
    usuario = Usuario(
        id_usuario=5,
        rut="12.345.678-5",
        nombre="Cuenta Demo",
        correo="cuenta@ejemplo.cl",
        password_hash=crear_hash_contrasenia("ClaveSegura9!"),
        rol="OPERADOR",
        habilitado=False,
    )
    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "obtener_usuario_por_correo",
        lambda correo: usuario,
    )

    with pytest.raises(ValueError, match="cuenta deshabilitada"):
        negocio_usuarios.autenticar("cuenta@ejemplo.cl", "ClaveSegura9!")


def test_usuario_no_administrador_no_puede_listar_cuentas(monkeypatch):
    operador = Usuario(
        id_usuario=7,
        rut="12.345.678-5",
        nombre="Operador",
        correo="operador@ejemplo.cl",
        password_hash="hash-no-usado",
        rol="OPERADOR",
        habilitado=True,
    )
    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "obtener_usuario_por_id",
        lambda id_usuario: operador,
    )

    with pytest.raises(PermissionError, match="Solo un administrador"):
        negocio_usuarios.listar_usuarios(operador)


def test_no_se_puede_desactivar_el_ultimo_administrador(monkeypatch):
    administrador = Usuario(
        id_usuario=1,
        rut="12.345.678-5",
        nombre="Administradora",
        correo="admin@ejemplo.cl",
        password_hash="hash-no-usado",
        rol="ADMINISTRADOR",
        habilitado=True,
    )
    sesion_admin = Usuario(
        id_usuario=2,
        rut="11.111.111-1",
        nombre="Otra Administradora",
        correo="otra-admin@ejemplo.cl",
        password_hash="hash-no-usado",
        rol="ADMINISTRADOR",
        habilitado=True,
    )
    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "obtener_usuario_por_id",
        lambda id_usuario: sesion_admin if id_usuario == 2 else administrador,
    )
    monkeypatch.setattr(
        negocio_usuarios.repositorio,
        "contar_administradores_activos",
        lambda: 1,
    )

    with pytest.raises(ValueError, match="sin administrador activo"):
        negocio_usuarios.desactivar_usuario(1, sesion_admin)
