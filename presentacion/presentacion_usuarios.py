from getpass import getpass

from prettytable import PrettyTable

from auxiliares.validaciones import (
    ROLES_USUARIO,
    texto_obligatorio,
    validar_contrasenia,
    validar_correo,
    validar_rut,
)
from negocio import negocio_usuarios


def _solicitar_valor(mensaje, validador):
    while True:
        valor = input(mensaje)
        try:
            return validador(valor)
        except ValueError as error:
            print(error)


def _solicitar_contrasenia(mensaje="Contraseña: "):
    while True:
        valor = getpass(mensaje)
        try:
            return validar_contrasenia(valor)
        except ValueError as error:
            print(error)


def _solicitar_rol():
    while True:
        print("Roles disponibles:")
        for rol in ROLES_USUARIO:
            print(f"- {rol}")
        try:
            return negocio_usuarios.roles_disponibles()[
                ROLES_USUARIO.index(
                    input("Rol: ").strip().upper()
                )
            ]
        except ValueError:
            print("El rol debe ser ADMINISTRADOR u OPERADOR.")


def registrar_administrador_inicial():
    print("\nCREAR PRIMER ADMINISTRADOR")
    print("Esta opción solo está disponible antes del primer registro.")
    datos = {
        "rut": _solicitar_valor("RUT: ", validar_rut),
        "nombre": _solicitar_valor(
            "Nombre completo: ",
            lambda valor: texto_obligatorio(valor, "Nombre"),
        ),
        "correo": _solicitar_valor("Correo: ", validar_correo),
        "contrasenia": _solicitar_contrasenia(),
    }
    usuario = negocio_usuarios.crear_administrador_inicial(datos)
    print(f"Administrador creado con ID {usuario.id_usuario}.")
    return usuario


def iniciar_sesion():
    print("\nINICIO DE SESIÓN")
    while True:
        identificador = input("RUT o correo: ").strip()
        if identificador:
            break
        print("Ingrese un RUT o correo.")

    while True:
        contrasenia = getpass("Contraseña: ")
        if contrasenia:
            break
        print("La contraseña es obligatoria.")

    usuario = negocio_usuarios.autenticar(identificador, contrasenia)
    print(f"Sesión iniciada. Bienvenida/o, {usuario.nombre} ({usuario.rol}).")
    return usuario


def mostrar_usuarios(usuario_actual):
    usuarios = negocio_usuarios.listar_usuarios(usuario_actual)
    if not usuarios:
        print("No hay usuarios registrados.")
        return

    tabla = PrettyTable()
    tabla.field_names = ["ID", "RUT", "Nombre", "Correo", "Rol", "Estado"]
    tabla.align = "l"
    for usuario in usuarios:
        estado = "Habilitado" if usuario.habilitado else "Deshabilitado"
        tabla.add_row(
            [
                usuario.id_usuario,
                usuario.rut,
                usuario.nombre,
                usuario.correo,
                usuario.rol,
                estado,
            ]
        )
    print(tabla)


def registrar_usuario(usuario_actual):
    print("\nREGISTRAR CUENTA")
    datos = {
        "rut": _solicitar_valor("RUT: ", validar_rut),
        "nombre": _solicitar_valor(
            "Nombre completo: ",
            lambda valor: texto_obligatorio(valor, "Nombre"),
        ),
        "correo": _solicitar_valor("Correo: ", validar_correo),
        "contrasenia": _solicitar_contrasenia(),
        "rol": _solicitar_rol(),
    }
    usuario = negocio_usuarios.crear_usuario(datos, usuario_actual)
    print(f"Usuario creado con ID {usuario.id_usuario}.")


def actualizar_usuario(usuario_actual):
    id_usuario = _solicitar_valor(
        "ID del usuario a actualizar: ",
        lambda valor: int(texto_obligatorio(valor, "ID")),
    )
    usuario = negocio_usuarios.obtener_usuario(id_usuario, usuario_actual)
    print(
        f"Actual: {usuario.nombre} | {usuario.correo} | "
        f"{usuario.rol} | {'Habilitado' if usuario.habilitado else 'Deshabilitado'}"
    )
    nombre = input("Nuevo nombre (Enter conserva): ").strip()
    correo = input("Nuevo correo (Enter conserva): ").strip()
    rol = input("Nuevo rol ADMINISTRADOR/OPERADOR (Enter conserva): ")
    datos = {
        "nombre": nombre or None,
        "correo": correo or None,
        "rol": rol.strip().upper() or None,
    }
    actualizado = negocio_usuarios.actualizar_usuario(
        id_usuario,
        datos,
        usuario_actual,
    )
    print(f"Usuario {actualizado.id_usuario} actualizado.")


def cambiar_contrasenia(usuario_actual):
    id_usuario = _solicitar_valor(
        "ID del usuario: ",
        lambda valor: int(texto_obligatorio(valor, "ID")),
    )
    contrasenia = _solicitar_contrasenia("Nueva contraseña: ")
    negocio_usuarios.cambiar_contrasenia(
        id_usuario,
        contrasenia,
        usuario_actual,
    )
    print("La contraseña fue actualizada.")


def cambiar_estado_usuario(usuario_actual, activar):
    id_usuario = _solicitar_valor(
        "ID del usuario: ",
        lambda valor: int(texto_obligatorio(valor, "ID")),
    )
    if activar:
        usuario = negocio_usuarios.activar_usuario(id_usuario, usuario_actual)
        print(f"La cuenta {usuario.id_usuario} quedó habilitada.")
    else:
        usuario = negocio_usuarios.desactivar_usuario(id_usuario, usuario_actual)
        print(f"La cuenta {usuario.id_usuario} quedó deshabilitada.")
