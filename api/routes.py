from fastapi import APIRouter, HTTPException, Query, status
from peewee import IntegrityError

from api.schemas import (
    ImagenVehiculo,
    MantencionCrear,
    MantencionRespuesta,
    VehiculoActualizar,
    VehiculoCrear,
    VehiculoRespuesta,
)
from datos.modelos.models import Mantencion
from negocio import negocio_mantenciones, negocio_vehiculos

router = APIRouter(prefix="/api/v1", tags=["Control de vehículos"])


def _vehiculo_a_respuesta(vehiculo, imagen_url=None):
    return VehiculoRespuesta(
        id_vehiculo=vehiculo.id_vehiculo,
        patente=vehiculo.patente,
        vin=vehiculo.vin,
        propietario_id=vehiculo.propietario_id,
        tipo_vehiculo_id=vehiculo.tipo_id,
        modelo_id=vehiculo.modelo_id,
        anio=vehiculo.anio,
        color=vehiculo.color,
        kilometraje=vehiculo.kilometraje,
        estado=vehiculo.estado,
        imagen_url=imagen_url or getattr(vehiculo, "imagen_url", None),
    )


def _mantencion_a_respuesta(mantencion):
    return MantencionRespuesta(
        id_mantencion=mantencion.id_mantencion,
        vehiculo_id=mantencion.vehiculo_id,
        taller_id=mantencion.taller_id,
        tipo_mantencion_id=mantencion.tipo_mantencion_id,
        fecha_ingreso=mantencion.fecha_ingreso,
        tipo_trabajo=mantencion.tipo_trabajo,
        kilometraje=mantencion.kilometraje,
        observaciones=mantencion.observaciones,
        costo_mano_obra=mantencion.costo_mano_obra,
        costo_repuestos=mantencion.costo_repuestos,
        costo_total=mantencion.costo_total,
        estado=mantencion.estado,
    )


@router.get("/salud", summary="Comprobar disponibilidad de la API")
def salud():
    return {"estado": "ok", "servicio": "control-vehiculos-api", "version": "1.0.0"}


@router.get("/vehiculos", response_model=list[VehiculoRespuesta], summary="Listar vehículos")
def listar_vehiculos(estado: str | None = Query(default=None)):
    vehiculos = negocio_vehiculos.listar_vehiculos()
    if estado:
        estado = estado.upper()
        vehiculos = [vehiculo for vehiculo in vehiculos if vehiculo.estado == estado]
    return [_vehiculo_a_respuesta(vehiculo) for vehiculo in vehiculos]


@router.get("/vehiculos/{id_vehiculo}", response_model=VehiculoRespuesta, summary="Obtener un vehículo")
def obtener_vehiculo(id_vehiculo: int):
    try:
        return _vehiculo_a_respuesta(negocio_vehiculos.obtener_vehiculo(id_vehiculo))
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.post("/vehiculos", response_model=VehiculoRespuesta, status_code=status.HTTP_201_CREATED, summary="Crear un vehículo")
def crear_vehiculo(datos: VehiculoCrear):
    try:
        payload = datos.model_dump()
        if payload.get("imagen_url"):
            payload["imagen_url"] = str(payload["imagen_url"])
        vehiculo = negocio_vehiculos.crear_vehiculo(payload)
        return _vehiculo_a_respuesta(vehiculo)
    except (ValueError, IntegrityError) as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.put("/vehiculos/{id_vehiculo}", response_model=VehiculoRespuesta, summary="Actualizar un vehículo")
def actualizar_vehiculo(id_vehiculo: int, datos: VehiculoActualizar):
    try:
        payload = datos.model_dump()
        if payload.get("imagen_url"):
            payload["imagen_url"] = str(payload["imagen_url"])
        vehiculo = negocio_vehiculos.actualizar_vehiculo(id_vehiculo, payload)
        return _vehiculo_a_respuesta(vehiculo)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.delete("/vehiculos/{id_vehiculo}", status_code=status.HTTP_204_NO_CONTENT, summary="Eliminar un vehículo")
def eliminar_vehiculo(id_vehiculo: int):
    try:
        negocio_vehiculos.eliminar_vehiculo(id_vehiculo)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.get("/vehiculos/{id_vehiculo}/mantenciones", response_model=list[MantencionRespuesta], summary="Consultar historial")
def historial_mantenciones(id_vehiculo: int):
    try:
        return [_mantencion_a_respuesta(item) for item in negocio_mantenciones.historial_por_vehiculo(id_vehiculo)]
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error


@router.post("/mantenciones", response_model=MantencionRespuesta, status_code=status.HTTP_201_CREATED, summary="Registrar mantención")
def registrar_mantencion(datos: MantencionCrear):
    try:
        mantencion = negocio_mantenciones.registrar_mantencion(datos.model_dump())
        return _mantencion_a_respuesta(mantencion)
    except (ValueError, IntegrityError) as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.get("/mantenciones/pendientes", response_model=list[MantencionRespuesta], summary="Listar mantenciones pendientes")
def mantenciones_pendientes():
    return [_mantencion_a_respuesta(item) for item in negocio_mantenciones.mantenciones_pendientes()]


@router.patch("/mantenciones/{id_mantencion}/completar", response_model=MantencionRespuesta, summary="Completar mantención")
def completar_mantencion(id_mantencion: int):
    try:
        return _mantencion_a_respuesta(negocio_mantenciones.completar_mantencion(id_mantencion))
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.get("/catalogos", summary="Obtener catálogos para formularios")
def catalogos():
    vehiculos = negocio_vehiculos.obtener_catalogos()
    mantenciones = negocio_mantenciones.obtener_catalogos_mantencion()
    return {
        "propietarios": [{"id": item.id_propietario, "nombre": item.nombre} for item in vehiculos["propietarios"]],
        "tipos_vehiculo": [{"id": item.id_tipo_vehiculo, "nombre": item.nombre} for item in vehiculos["tipos"]],
        "modelos": [{"id": item.id_modelo, "nombre": item.nombre, "marca_id": item.marca_id} for item in vehiculos["modelos"]],
        "talleres": [{"id": item.id_taller, "nombre": item.nombre} for item in mantenciones["talleres"]],
        "tipos_mantencion": [{"id": item.id_tipo_mantencion, "nombre": item.nombre} for item in mantenciones["tipos"]],
        "repuestos": [{"id": item.id_repuesto, "nombre": item.nombre, "stock": item.stock, "precio_unitario": str(item.precio_unitario)} for item in mantenciones["repuestos"]],
    }


@router.post("/vehiculos/{id_vehiculo}/imagen", response_model=ImagenVehiculo, summary="Registrar referencia de imagen")
def referencia_imagen(id_vehiculo: int, imagen: ImagenVehiculo):
    """Valida una referencia externa; las imágenes no se guardan como binarios."""
    try:
        vehiculo = negocio_vehiculos.obtener_vehiculo(id_vehiculo)
        vehiculo.imagen_url = str(imagen.url)
        vehiculo.save()
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return imagen

# Integración académica basada en la guía del docente.
from api.schemas import PostActualizar, PostCrear
from integraciones import jsonplaceholder

jsonplaceholder_router = APIRouter(
    prefix="/api/v1/jsonplaceholder/posts",
    tags=["JsonPlaceholder - Posts"],
)


@jsonplaceholder_router.get("", summary="GET: obtener publicaciones de JsonPlaceholder")
def jsonplaceholder_listar_posts():
    return jsonplaceholder.listar_posts()


@jsonplaceholder_router.get("/{id_post}", summary="GET: obtener una publicación")
def jsonplaceholder_obtener_post(id_post: int):
    try:
        return jsonplaceholder.obtener_post(id_post)
    except jsonplaceholder.JsonPlaceholderError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


@jsonplaceholder_router.post("", status_code=status.HTTP_201_CREATED, summary="POST: crear publicación")
def jsonplaceholder_crear_post(datos: PostCrear):
    try:
        return jsonplaceholder.crear_post(**datos.model_dump(by_alias=False))
    except jsonplaceholder.JsonPlaceholderError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


@jsonplaceholder_router.put("/{id_post}", summary="PUT: modificar publicación")
def jsonplaceholder_actualizar_post(id_post: int, datos: PostActualizar):
    if datos.id != id_post:
        raise HTTPException(status_code=400, detail="El id de la ruta debe coincidir con el id del cuerpo.")
    try:
        return jsonplaceholder.actualizar_post(
            id_post=id_post,
            user_id=datos.userId,
            title=datos.title,
            body=datos.body,
        )
    except jsonplaceholder.JsonPlaceholderError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


@jsonplaceholder_router.delete("/{id_post}", status_code=status.HTTP_204_NO_CONTENT, summary="DELETE: eliminar publicación")
def jsonplaceholder_eliminar_post(id_post: int):
    try:
        jsonplaceholder.eliminar_post(id_post)
    except jsonplaceholder.JsonPlaceholderError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error
