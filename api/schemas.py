from datetime import date
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator

from auxiliares.validaciones import normalizar_patente, normalizar_vin


class VehiculoBase(BaseModel):
    patente: str = Field(min_length=5, max_length=10)
    vin: str = Field(min_length=17, max_length=17)
    propietario_id: int = Field(gt=0)
    tipo_vehiculo_id: int = Field(gt=0)
    modelo_id: int = Field(gt=0)
    anio: int = Field(ge=1950, le=2100)
    color: str = Field(min_length=1, max_length=30)
    kilometraje: int = Field(ge=0)
    estado: str = Field(default="ACTIVO", pattern="^(ACTIVO|EN_MANTENCION|INACTIVO)$")

    @field_validator("patente")
    @classmethod
    def validar_patente(cls, value: str) -> str:
        return normalizar_patente(value)

    @field_validator("vin")
    @classmethod
    def validar_vin(cls, value: str) -> str:
        return normalizar_vin(value)

    @field_validator("color")
    @classmethod
    def validar_color(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El color es obligatorio.")
        return value


class VehiculoCrear(VehiculoBase):
    imagen_url: Optional[HttpUrl] = Field(
        default=None,
        description="URL externa de la imagen; no se almacenan archivos binarios.",
    )


class VehiculoActualizar(VehiculoBase):
    imagen_url: Optional[HttpUrl] = None


class VehiculoRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_vehiculo: int
    patente: str
    vin: str
    propietario_id: int
    tipo_vehiculo_id: int
    modelo_id: int
    anio: int
    color: str
    kilometraje: int
    estado: str
    imagen_url: Optional[HttpUrl] = None


class MantencionCrear(BaseModel):
    vehiculo_id: int = Field(gt=0)
    taller_id: int = Field(gt=0)
    tipo_mantencion_id: int = Field(gt=0)
    tipo_trabajo: str = Field(pattern="^(PREVENTIVA|REPARACION)$")
    kilometraje: int = Field(ge=0)
    costo_mano_obra: Decimal = Field(ge=0)
    costo_diagnostico: Decimal = Field(default=Decimal("0"), ge=0)
    observaciones: Optional[str] = Field(default=None, max_length=2000)
    repuestos: list[dict] = Field(default_factory=list)


class MantencionRespuesta(BaseModel):
    id_mantencion: int
    vehiculo_id: int
    taller_id: int
    tipo_mantencion_id: int
    fecha_ingreso: date
    tipo_trabajo: str
    kilometraje: int
    observaciones: Optional[str]
    costo_mano_obra: Decimal
    costo_repuestos: Decimal
    costo_total: Decimal
    estado: str


class ImagenVehiculo(BaseModel):
    url: HttpUrl
    descripcion: Optional[str] = Field(default=None, max_length=200)


class PostCrear(BaseModel):
    userId: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=255)
    body: str = Field(min_length=1)

    model_config = ConfigDict(populate_by_name=True)


class PostActualizar(PostCrear):
    id: int = Field(gt=0)
