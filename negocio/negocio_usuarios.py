from peewee import DataError, IntegrityError

from auxiliares.seguridad import (
    crear_hash_contrasenia,
    hash_necesita_actualizacion,
    verificar_contrasenia,
)
from auxiliares.validaciones import (
    ROLES_USUARIO,
    texto_obligatorio,
    validar_contrasenia,
    validar_correo,
    validar_rol,
    validar_rut,
)
from datos.modelos.models import Usuario
from datos.repositorio import usuario_repositorio as repositorio


MENSAJE_CREDENCIALES = "RUT/correo o contraseña incorrectos, o cuenta deshabilitada."


def _exigir_administrador(usuario_actual):
    if usuario_actual is None or usuario_actual.id_usuario is None:
        raise PermissionError("Se requiere una sesión de administrador.")

    guardado = repositorio.obtener_usuario_por_id(usuario_actual.id_usuario)
    if guardado is None or not guardado.habilitado:
        raise PermissionError("La sesión no está habilitada.")
    if guardado.rol != "ADMINISTRADOR":
        raise PermissionError("Solo un administrador puede gestionar usuarios.")
    return guardado


def listar_usuarios(usuario_actual):
    _exigir_administrador(usuario_actual)
    return repositorio.listar_usuarios()


def obtener_usuario(id_usuario, usuario_actual):
    _exigir_administrador(usuario_actual)
    usuario = repositorio.obtener_usuario_por_id(id_usuario)
    if usuario is None:
        raise ValueError("No se encontró un usuario con ese ID.")
    return usuario


def _normalizar_datos(datos, rol_por_defecto):
    rut = validar_rut(datos.get("rut", ""))
    nombre = texto_obligatorio(datos.get("nombre", ""), "Nombre")
    if len(nombre) > 80:
        raise ValueError("El nombre no puede superar 80 caracteres.")
    correo = validar_correo(datos.get("correo", ""))
    contrasenia = validar_contrasenia(datos.get("contrasenia", ""))
    rol = validar_rol(datos.get("rol", rol_por_defecto))
    return rut, nombre, correo, contrasenia, rol


def crear_administrador_inicial(datos):
    if repositorio.contar_usuarios() != 0:
        raise ValueError("El administrador inicial ya fue creado.")

    rut, nombre, correo, contrasenia, _ = _normalizar_datos(
        datos,
        "ADMINISTRADOR",
    )
    usuario = Usuario(
        rut=rut,
        nombre=nombre,
        correo=correo,
        password_hash=crear_hash_contrasenia(contrasenia),
        rol="ADMINISTRADOR",
        habilitado=True,
    )
    try:
        return repositorio.guardar_usuario(usuario)
    except IntegrityError as error:
        raise ValueError("El RUT o correo ya están registrados.") from error
    except DataError as error:
        raise ValueError("Uno de los datos supera el tamaño permitido.") from error


def crear_usuario(datos, usuario_actual):
    _exigir_administrador(usuario_actual)
    rut, nombre, correo, contrasenia, rol = _normalizar_datos(
        datos,
        "OPERADOR",
    )
    usuario = Usuario(
        rut=rut,
        nombre=nombre,
        correo=correo,
        password_hash=crear_hash_contrasenia(contrasenia),
        rol=rol,
        habilitado=True,
    )
    try:
        return repositorio.guardar_usuario(usuario)
    except IntegrityError as error:
        raise ValueError("El RUT o correo ya están registrados.") from error
    except DataError as error:
        raise ValueError("Uno de los datos supera el tamaño permitido.") from error


def autenticar(identificador, contrasenia):
    identificador = str(identificador).strip()
    if not identificador or not contrasenia:
        raise ValueError(MENSAJE_CREDENCIALES)

    try:
        if "@" in identificador:
            usuario = repositorio.obtener_usuario_por_correo(
                validar_correo(identificador)
            )
        else:
            usuario = repositorio.obtener_usuario_por_rut(
                validar_rut(identificador)
            )
    except ValueError:
        raise ValueError(MENSAJE_CREDENCIALES) from None

    if usuario is None or not usuario.habilitado:
        raise ValueError(MENSAJE_CREDENCIALES)
    if not verificar_contrasenia(contrasenia, usuario.password_hash):
        raise ValueError(MENSAJE_CREDENCIALES)

    if hash_necesita_actualizacion(usuario.password_hash):
        usuario.password_hash = crear_hash_contrasenia(contrasenia)
        repositorio.actualizar_usuario(usuario)

    return usuario


def actualizar_usuario(id_usuario, datos, usuario_actual):
    administrador = _exigir_administrador(usuario_actual)
    usuario = repositorio.obtener_usuario_por_id(id_usuario)
    if usuario is None:
        raise ValueError("No se encontró un usuario con ese ID.")

    nombre = datos.get("nombre")
    correo = datos.get("correo")
    rol = datos.get("rol")

    if nombre is not None:
        usuario.nombre = texto_obligatorio(nombre, "Nombre")
        if len(usuario.nombre) > 80:
            raise ValueError("El nombre no puede superar 80 caracteres.")
    if correo is not None:
        usuario.correo = validar_correo(correo)
    if rol is not None:
        nuevo_rol = validar_rol(rol)
        if usuario.rol == "ADMINISTRADOR" and nuevo_rol != "ADMINISTRADOR":
            if repositorio.contar_administradores_activos() <= 1:
                raise ValueError("No se puede dejar el sistema sin administrador activo.")
        usuario.rol = nuevo_rol

    if (
        usuario.id_usuario == administrador.id_usuario
        and usuario.rol != "ADMINISTRADOR"
        and repositorio.contar_administradores_activos() <= 1
    ):
        raise ValueError("No se puede dejar el sistema sin administrador activo.")

    try:
        return repositorio.actualizar_usuario(usuario)
    except IntegrityError as error:
        raise ValueError("El correo ya está registrado por otra cuenta.") from error
    except DataError as error:
        raise ValueError("Uno de los datos supera el tamaño permitido.") from error


def cambiar_contrasenia(id_usuario, contrasenia, usuario_actual):
    _exigir_administrador(usuario_actual)
    usuario = repositorio.obtener_usuario_por_id(id_usuario)
    if usuario is None:
        raise ValueError("No se encontró un usuario con ese ID.")

    contrasenia = validar_contrasenia(contrasenia)
    usuario.password_hash = crear_hash_contrasenia(contrasenia)
    try:
        return repositorio.actualizar_usuario(usuario)
    except DataError as error:
        raise ValueError("No se pudo guardar el hash de la contraseña.") from error


def desactivar_usuario(id_usuario, usuario_actual):
    administrador = _exigir_administrador(usuario_actual)
    usuario = repositorio.obtener_usuario_por_id(id_usuario)
    if usuario is None:
        raise ValueError("No se encontró un usuario con ese ID.")
    if not usuario.habilitado:
        raise ValueError("La cuenta ya está deshabilitada.")
    if usuario.id_usuario == administrador.id_usuario:
        raise ValueError("No puedes deshabilitar la cuenta de tu sesión actual.")
    if (
        usuario.rol == "ADMINISTRADOR"
        and repositorio.contar_administradores_activos() <= 1
    ):
        raise ValueError("No se puede dejar el sistema sin administrador activo.")

    usuario.desactivar()
    return repositorio.actualizar_usuario(usuario)


def activar_usuario(id_usuario, usuario_actual):
    _exigir_administrador(usuario_actual)
    usuario = repositorio.obtener_usuario_por_id(id_usuario)
    if usuario is None:
        raise ValueError("No se encontró un usuario con ese ID.")
    if usuario.habilitado:
        raise ValueError("La cuenta ya está habilitada.")

    usuario.activar()
    return repositorio.actualizar_usuario(usuario)


def roles_disponibles():
    return ROLES_USUARIO
