"""
ContraCultura - La tienda de música más cool

Aplicación web para gestionar productos musicales.
Hecha con FastAPI y MySQL (sin ORM) para el taller de Acceso a Datos.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.routers import productos, pages
from app.database import test_connection


# Configuración de FastAPI
app = FastAPI(
    title="ContraCultura",
    description="""
## 🎸 Sistema CRUD de Productos - ContraCultura

Aplicación web completa para gestionar el catálogo de productos de la tienda ContraCultura.

### Características principales:

* **CRUD Completo**: Crear, Leer, Actualizar y Eliminar productos
* **SQL Directo**: Sin ORM, usando sentencias SQL nativas con mysql-connector
* **Validaciones**: Pydantic para validación de datos de entrada
* **Interfaz Web**: Páginas HTML con diseño moderno y responsivo
* **Paginación**: Listados con paginación y filtros
* **Soft Delete**: Opción de eliminación lógica o física

### Categorías de productos:
- 🎵 Vinilos
- 💿 CDs
- 📼 Cassettes
- 👕 Merchandising
- 🖼️ Posters

### Tecnologías utilizadas:
- **FastAPI**: Framework web moderno y rápido
- **Pydantic**: Validación de datos
- **MySQL**: Base de datos relacional
- **mysql-connector-python**: Driver nativo (sin ORM)
- **Jinja2**: Motor de plantillas HTML
    """,
    version="1.0.0",
    contact={
        "name": "ContraCultura",
        "email": "info@contracultura.com",
    },
    license_info={
        "name": "MIT",
    },
    openapi_tags=[
        {
            "name": "Productos",
            "description": "Operaciones CRUD para gestionar el catálogo de productos.",
        },
        {
            "name": "Sistema",
            "description": "Endpoints de estado y salud del sistema.",
        },
    ],
)


# Archivos CSS, JS e imágenes
app.mount("/static", StaticFiles(directory="app/static"), name="static")


# CORS para poder hacer llamadas desde el navegador
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción cambiar por el dominio real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Incluir las rutas
app.include_router(pages.router)

# API de productos
app.include_router(productos.router)


@app.get(
    "/api/ping",
    tags=["Sistema"],
    summary="Health check",
    description="Verifica que la API está funcionando.",
)
def ping():
    """Para ver si la API responde."""
    return {"message": "pong"}


@app.get(
    "/api/health",
    tags=["Sistema"],
    summary="Estado del sistema",
    description="Verifica la conexión a la base de datos y el estado general.",
)
def health_check():
    """Para ver si todo funciona bien (BD, API, etc)."""
    db_status = "connected" if test_connection() else "disconnected"
    
    return {
        "status": "ok" if db_status == "connected" else "degraded",
        "database": db_status,
        "api": "running",
    }
