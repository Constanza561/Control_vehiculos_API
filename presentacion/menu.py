from peewee import DataError, IntegrityError, OperationalError, PeeweeException

from datos.repositorio import usuario_repositorio
from negocio import negocio_mantenciones, negocio_usuarios, negocio_vehiculos
from presentacion import (
    presentacion_mantenciones,
    presentacion_usuarios,
    presentacion_vehiculos,
)


def _leer_id(mensaje):
    while True:
        valor = input(mensaje).strip()
        try:
            return int(valor)
        except ValueError:
            print("Ingrese un ID numérico válido.")


def _mostrar_catalogos_vehiculo():
    catalogos = negocio_vehiculos.obtener_catalogos()
    print("\nPROPIETARIOS")
    for elemento in catalogos["propietarios"]:
        print(f"  {elemento.id_propietario}. {elemento.nombre}")
    print("TIPOS DE VEHÍCULO")
    for elemento in catalogos["tipos"]:
        print(f"  {elemento.id_tipo_vehiculo}. {elemento.nombre}")
    print("MODELOS")
    for elemento in catalogos["modelos"]:
        print(f"  {elemento.id_modelo}. {elemento.marca.nombre} {elemento.nombre}")


def _leer_datos_vehiculo(vehiculo=None):
    _mostrar_catalogos_vehiculo()
    if vehiculo is None:
        valores = {
            "patente": input("Patente: "),
            "vin": input("VIN (17 caracteres): "),
            "anio": input("Año: "),
            "color": input("Color: "),
            "kilometraje": input("Kilometraje: "),
        }
    else:
        valores = {
            "patente": input(f"Patente [{vehiculo.patente}]: ").strip()
            or vehiculo.patente,
            "vin": input(f"VIN [{vehiculo.vin}]: ").strip() or vehiculo.vin,
            "anio": input(f"Año [{vehiculo.anio}]: ").strip() or vehiculo.anio,
            "color": input(f"Color [{vehiculo.color}]: ").strip() or vehiculo.color,
            "kilometraje": input(
                f"Kilometraje [{vehiculo.kilometraje}]: "
            ).strip()
            or vehiculo.kilometraje,
        }

    propietario_id = vehiculo.propietario.id_propietario if vehiculo else ""
    tipo_id = vehiculo.tipo.id_tipo_vehiculo if vehiculo else ""
    modelo_id = vehiculo.modelo.id_modelo if vehiculo else ""
    valores["propietario_id"] = input(
        f"ID propietario [{propietario_id}]: "
    ).strip() or propietario_id
    valores["tipo_vehiculo_id"] = input(
        f"ID tipo de vehículo [{tipo_id}]: "
    ).strip() or tipo_id
    valores["modelo_id"] = input(
        f"ID modelo [{modelo_id}]: "
    ).strip() or modelo_id
    return valores


def _registrar_vehiculo():
    nuevo = negocio_vehiculos.crear_vehiculo(_leer_datos_vehiculo())
    print(f"Vehículo registrado con ID {nuevo.id_vehiculo}.")


def _actualizar_vehiculo():
    id_vehiculo = _leer_id("ID del vehículo que desea actualizar: ")
    actual = negocio_vehiculos.obtener_vehiculo(id_vehiculo)
    datos = _leer_datos_vehiculo(actual)
    print(f"Estado actual: {actual.estado}")
    nuevo_estado = input(
        "Nuevo estado [ACTIVO/EN_MANTENCION/INACTIVO; Enter conserva]: "
    ).strip().upper()
    if nuevo_estado:
        datos["estado"] = nuevo_estado
    actualizado = negocio_vehiculos.actualizar_vehiculo(id_vehiculo, datos)
    print(f"Vehículo {actualizado.id_vehiculo} actualizado.")


def _eliminar_vehiculo():
    id_vehiculo = _leer_id("ID del vehículo que desea eliminar: ")
    vehiculo = negocio_vehiculos.obtener_vehiculo(id_vehiculo)
    confirmacion = input(
        f"¿Eliminar {vehiculo.patente}? Escriba SI para confirmar: "
    ).strip().upper()
    if confirmacion == "SI":
        negocio_vehiculos.eliminar_vehiculo(id_vehiculo)
        print("Vehículo eliminado.")
    else:
        print("Operación cancelada.")


def _registrar_mantencion():
    vehiculos = negocio_vehiculos.listar_vehiculos()
    print("\nVEHÍCULOS")
    for vehiculo in vehiculos:
        print(f"  {vehiculo.id_vehiculo}. {vehiculo.patente} — {vehiculo.modelo}")

    catalogos = negocio_mantenciones.obtener_catalogos_mantencion()
    print("\nTALLERES")
    for taller in catalogos["talleres"]:
        print(f"  {taller.id_taller}. {taller.nombre}")
    print("TIPOS DE MANTENCIÓN")
    for tipo in catalogos["tipos"]:
        print(f"  {tipo.id_tipo_mantencion}. {tipo.nombre}")
    print("REPUESTOS DISPONIBLES")
    for repuesto in catalogos["repuestos"]:
        print(
            f"  {repuesto.id_repuesto}. {repuesto.nombre} "
            f"| stock: {repuesto.stock} | ${repuesto.precio_unitario:,.0f}"
        )

    seleccion_repuestos = []
    while True:
        id_repuesto = input(
            "ID del repuesto (Enter para terminar): "
        ).strip()
        if not id_repuesto:
            break
        cantidad = input("Cantidad: ").strip()
        seleccion_repuestos.append(
            {"id_repuesto": id_repuesto, "cantidad": cantidad}
        )

    datos = {
        "vehiculo_id": input("ID del vehículo: "),
        "taller_id": input("ID del taller: "),
        "tipo_mantencion_id": input("ID del tipo de mantención: "),
        "tipo_trabajo": input("Tipo de trabajo [PREVENTIVA/REPARACION]: "),
        "kilometraje": input("Kilometraje de ingreso: "),
        "costo_mano_obra": input("Costo de mano de obra: "),
        "costo_diagnostico": input("Costo de diagnóstico [0]: ") or "0",
        "observaciones": input("Observaciones (opcional): "),
        "repuestos": seleccion_repuestos,
    }
    mantencion = negocio_mantenciones.registrar_mantencion(datos)
    print(
        f"Mantención {mantencion.id_mantencion} registrada. "
        f"Total: ${mantencion.costo_total:,.0f}."
    )


def _completar_mantencion():
    id_mantencion = _leer_id("ID de la mantención completada: ")
    mantencion = negocio_mantenciones.completar_mantencion(id_mantencion)
    print(f"Mantención {mantencion.id_mantencion} marcada como COMPLETADA.")


def _menu_usuarios(usuario_actual):
    while True:
        print("\nADMINISTRACIÓN DE USUARIOS")
        print("1. Listar usuarios")
        print("2. Registrar usuario")
        print("3. Actualizar nombre, correo o rol")
        print("4. Cambiar contraseña de una cuenta")
        print("5. Deshabilitar cuenta")
        print("6. Habilitar cuenta")
        print("0. Volver al menú principal")
        opcion = input("Seleccione una opción: ").strip()
        try:
            if opcion == "1":
                presentacion_usuarios.mostrar_usuarios(usuario_actual)
            elif opcion == "2":
                presentacion_usuarios.registrar_usuario(usuario_actual)
            elif opcion == "3":
                presentacion_usuarios.actualizar_usuario(usuario_actual)
            elif opcion == "4":
                presentacion_usuarios.cambiar_contrasenia(usuario_actual)
            elif opcion == "5":
                presentacion_usuarios.cambiar_estado_usuario(
                    usuario_actual,
                    activar=False,
                )
            elif opcion == "6":
                presentacion_usuarios.cambiar_estado_usuario(
                    usuario_actual,
                    activar=True,
                )
            elif opcion == "0":
                return
            else:
                print("Opción inválida.")
        except (ValueError, PermissionError) as error:
            print(f"No se pudo completar: {error}")
        except IntegrityError:
            print("El dato ya está registrado o tiene una relación existente.")
        except DataError:
            print("Uno de los datos no cumple el formato o tamaño de la base.")
        except OperationalError as error:
            print(f"Error de operación en MySQL: {error}")
        except PeeweeException as error:
            print(f"Error de base de datos: {error}")


def mostrar_menu(usuario_actual):
    print("\nCONTROL DE VEHÍCULOS Y MANTENCIONES")
    print(f"Sesión: {usuario_actual.nombre} | Rol: {usuario_actual.rol}")
    print("1. Listar vehículos")
    print("2. Consultar vehículo por ID")
    print("3. Registrar vehículo")
    print("4. Actualizar vehículo")
    print("5. Eliminar vehículo")
    print("6. Registrar mantención")
    print("7. Consultar historial de mantenciones")
    print("8. Ver mantenciones pendientes")
    print("9. Marcar mantención como completada")
    if usuario_actual.es_administrador():
        print("10. Administración de usuarios")
    print("11. Cerrar sesión")
    print("0. Salir")


def _ejecutar_opcion(opcion, usuario_actual):
    if opcion == "1":
        presentacion_vehiculos.mostrar_vehiculos()
    elif opcion == "2":
        vehiculo = negocio_vehiculos.obtener_vehiculo(
            _leer_id("ID del vehículo: ")
        )
        presentacion_vehiculos.mostrar_vehiculo(vehiculo)
    elif opcion == "3":
        _registrar_vehiculo()
    elif opcion == "4":
        _actualizar_vehiculo()
    elif opcion == "5":
        _eliminar_vehiculo()
    elif opcion == "6":
        _registrar_mantencion()
    elif opcion == "7":
        presentacion_mantenciones.mostrar_historial(
            _leer_id("ID del vehículo: ")
        )
    elif opcion == "8":
        presentacion_mantenciones.mostrar_pendientes()
    elif opcion == "9":
        _completar_mantencion()
    elif opcion == "10" and usuario_actual.es_administrador():
        _menu_usuarios(usuario_actual)
    else:
        print("Opción inválida o sin permisos.")


def cargar_menu():
    total_usuarios = usuario_repositorio.contar_usuarios()
    if total_usuarios == 0:
        presentacion_usuarios.registrar_administrador_inicial()

    while True:
        try:
            usuario_actual = presentacion_usuarios.iniciar_sesion()
            break
        except ValueError as error:
            print(error)
            continuar = input("¿Intentar nuevamente? [S/N]: ").strip().upper()
            if continuar != "S":
                print("Aplicación finalizada.")
                return

    while True:
        mostrar_menu(usuario_actual)
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            print("Aplicación finalizada.")
            return
        if opcion == "11":
            while True:
                try:
                    usuario_actual = presentacion_usuarios.iniciar_sesion()
                    break
                except ValueError as error:
                    print(error)
                    continuar = input(
                        "¿Intentar nuevamente? [S/N]: "
                    ).strip().upper()
                    if continuar != "S":
                        print("Aplicación finalizada.")
                        return
            continue
        try:
            _ejecutar_opcion(opcion, usuario_actual)
        except (ValueError, PermissionError) as error:
            print(f"No se pudo completar: {error}")
        except IntegrityError:
            print("La operación no se pudo completar por una relación existente.")
        except DataError as error:
            print(f"Los datos no coinciden con el tipo o tamaño esperado: {error}")
        except OperationalError as error:
            print(f"Error de operación en MySQL: {error}")
        except PeeweeException as error:
            print(f"Error de base de datos: {error}")
        except KeyboardInterrupt:
            print("\nAplicación finalizada.")
            return
