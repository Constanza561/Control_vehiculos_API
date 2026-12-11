from datos.modelos.models import Usuario


CAMPOS_PUBLICOS = (
    Usuario.id_usuario,
    Usuario.rut,
    Usuario.nombre,
    Usuario.correo,
    Usuario.rol,
    Usuario.fecha_creacion,
    Usuario.habilitado,
)


def listar_usuarios():
    consulta = (
        Usuario.select(*CAMPOS_PUBLICOS)
        .order_by(Usuario.id_usuario)
    )
    return list(consulta)


def obtener_usuario_por_id(id_usuario):
    return Usuario.get_or_none(Usuario.id_usuario == id_usuario)


def obtener_usuario_por_rut(rut):
    return Usuario.get_or_none(Usuario.rut == rut)


def obtener_usuario_por_correo(correo):
    return Usuario.get_or_none(Usuario.correo == correo)


def contar_usuarios():
    return Usuario.select().count()


def contar_administradores_activos():
    return (
        Usuario.select()
        .where(
            (Usuario.rol == "ADMINISTRADOR")
            & (Usuario.habilitado == True)
        )
        .count()
    )


def guardar_usuario(usuario):
    usuario.validar()
    usuario.save(force_insert=True)
    return usuario


def actualizar_usuario(usuario):
    usuario.validar()
    usuario.save()
    return usuario
