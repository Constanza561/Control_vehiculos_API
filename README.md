# Control de Vehículos API

Versión API del sistema de control de vehículos y mantenciones. El proyecto conserva la arquitectura por capas del repositorio original y adopta las ideas de los repositorios guía del docente: módulos separados, cliente HTTP con `requests`, operaciones CRUD, manejo de errores y configuración por entorno.

## Qué incluye

- API REST propia construida con **FastAPI** y documentación OpenAPI en `/docs`.
- CRUD de vehículos con validación de patente, VIN, año, kilometraje y estado.
- Registro de mantenciones, historial por vehículo, mantenciones pendientes y cierre de órdenes.
- Catálogos para poblar formularios: propietarios, tipos, modelos, talleres, tipos de mantención y repuestos.
- Persistencia MySQL mediante Peewee, reutilizando el dominio del proyecto original.
- Aplicación de consola original para mantener compatibilidad con la evaluación anterior.
- Cliente independiente de `JsonPlaceholder` con GET, POST, PUT y DELETE como ejemplo de consumo de API externa, siguiendo la guía del docente. Estas operaciones también están expuestas en `/api/v1/jsonplaceholder/posts` para probarlas desde Swagger.
- Modelos Peewee y scripts SQL completos de la guía docente para `Geo`, `Address`, `Company`, `User`, `Post`, `Comment`, `Album`, `Photo` y `Todo`, separados del dominio del taller.
- Imágenes mediante URL externa (`imagen_url`); no se guardan archivos binarios en Git ni en la base de datos.
- Pruebas automatizadas de dominio y validaciones.

## Arquitectura

```text
api/              Contratos Pydantic, rutas y aplicación FastAPI
auxiliares/       Seguridad y validaciones
datos/            Conexión, modelos Peewee, repositorios y SQL
negocio/          Reglas de negocio y casos de uso
presentacion/     Menús de consola
integraciones/    Cliente HTTP de JsonPlaceholder
 tests/            Pruebas automatizadas
```

## Requisitos

- Python 3.11 o superior.
- MySQL 8.0 o superior.
- Git.

## Instalación

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Linux/macOS
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
cp .env.example .env
```

En Windows, copia `.env.example` manualmente como `.env` si no utilizas `cp`. Completa las credenciales de MySQL. Nunca publiques `.env`.

## Base de datos

Para una instalación nueva, ejecuta en MySQL Workbench:

1. `datos/sql/01_esquema_mysql.sql`
2. `datos/sql/02_datos_demo.sql`

Para una base existente de la versión anterior, realiza primero un respaldo y luego ejecuta las migraciones necesarias, incluida `datos/sql/04_migracion_imagen_url.sql` solo si aún no existe la columna `imagen_url`.

## Ejecutar

API REST:

```bash
uvicorn api.app:app --reload
```

- Documentación interactiva: <http://127.0.0.1:8000/docs>
- OpenAPI JSON: <http://127.0.0.1:8000/openapi.json>
- Salud: `GET /api/v1/salud`

Aplicación de consola:

```bash
python main.py
```

## Endpoints principales

| Método | Ruta | Uso |
|---|---|---|
| GET | `/api/v1/vehiculos` | Listar vehículos; admite `?estado=ACTIVO` |
| GET | `/api/v1/vehiculos/{id}` | Consultar detalle |
| POST | `/api/v1/vehiculos` | Crear vehículo |
| PUT | `/api/v1/vehiculos/{id}` | Actualizar vehículo |
| DELETE | `/api/v1/vehiculos/{id}` | Eliminar vehículo sin dependencias |
| GET | `/api/v1/vehiculos/{id}/mantenciones` | Historial de mantenciones |
| POST | `/api/v1/mantenciones` | Registrar mantención y descontar repuestos |
| GET | `/api/v1/mantenciones/pendientes` | Listar órdenes pendientes |
| PATCH | `/api/v1/mantenciones/{id}/completar` | Completar una orden |
| GET | `/api/v1/catalogos` | Datos auxiliares para formularios |
| GET | `/api/v1/jsonplaceholder/posts` | Obtener publicaciones de JsonPlaceholder |
| POST | `/api/v1/jsonplaceholder/posts` | Crear publicación de prueba |
| PUT | `/api/v1/jsonplaceholder/posts/{id}` | Modificar publicación de prueba |
| DELETE | `/api/v1/jsonplaceholder/posts/{id}` | Eliminar publicación de prueba |

Ejemplo de creación:

```json
{
  "patente": "AB-CD12",
  "vin": "JTDBR32E720123456",
  "propietario_id": 1,
  "tipo_vehiculo_id": 1,
  "modelo_id": 1,
  "anio": 2020,
  "color": "Blanco",
  "kilometraje": 45000,
  "estado": "ACTIVO",
  "imagen_url": "https://images.example.org/vehiculos/corolla.jpg"
}
```

La URL es opcional y se valida como URL HTTP/HTTPS. La API guarda y devuelve únicamente el texto de la URL: no descarga, no convierte, no sube y no renderiza imágenes. El repositorio no contiene binarios y la política está documentada en `recursos_imagenes.md`.

## Pruebas

```bash
python -m pytest -q
python -m compileall -q api auxiliares datos negocio presentacion integraciones
```

## Manual de instalación y publicación

La instalación detallada de Python, VS Code, la extensión Python, MySQL Server, MySQL Workbench y Git está documentada en [MANUAL_INSTALACION_Y_PUBLICACION.md](MANUAL_INSTALACION_Y_PUBLICACION.md). También incluye la prueba de la API, la demostración de JsonPlaceholder y la publicación desde VS Code hacia GitHub.

## Referencias de la guía docente

- [AP_N2_C2_API](https://github.com/baileytorch/AP_N2_C2_API)
- [IEI_N2_C2_API](https://github.com/baileytorch/IEI_N2_C2_API)

La integración con JsonPlaceholder está aislada en `integraciones/jsonplaceholder.py`; no reemplaza la lógica del control de vehículos ni mezcla datos de demostración con la base real.


## Modelos de la guía docente

Los modelos de JsonPlaceholder se mantienen en módulos separados dentro de `datos/modelos/`, tal como en los repositorios del docente. `jsonplaceholder_models.py` centraliza las relaciones Peewee y los archivos individuales reexportan cada entidad para conservar los nombres y rutas esperados. La base de datos del taller y la base JsonPlaceholder son esquemas independientes.
