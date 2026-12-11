from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from peewee import PeeweeException
from fastapi.middleware.cors import CORSMiddleware

from api.routes import jsonplaceholder_router, router

app = FastAPI(
    title="Control de Vehículos API",
    description=(
        "API REST para administrar vehículos, mantenciones, repuestos y catálogos. "
        "Las imágenes se representan mediante URLs externas y no mediante binarios."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost", "http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(jsonplaceholder_router)


@app.exception_handler(PeeweeException)
async def manejar_error_base_datos(request: Request, exc: PeeweeException):
    """Evita exponer trazas SQL y entrega una respuesta JSON consistente."""
    return JSONResponse(
        status_code=503,
        content={
            "detail": "No fue posible completar la operación con la base de datos.",
            "tipo": "database_error",
        },
    )


@app.get("/", tags=["Sistema"])
def inicio():
    return {
        "nombre": "Control de Vehículos API",
        "documentacion": "/docs",
        "estado": "disponible",
    }
