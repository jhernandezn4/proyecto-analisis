from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.api.routes import producto
from app.database.db import engine, Base
import logging

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear las tablas en la base de datos
# NOTA: En producción, esto se debería hacer con Alembic
# Base.metadata.create_all(bind=engine)

# Crear la aplicación FastAPI
app = FastAPI(
    title="Sistema de Gestión de Inventario",
    description="""
    ## API REST para gestión de inventario
    
    Esta API permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) 
    sobre productos en un sistema de inventario.
    
    ### Características principales:
    
    * **CRUD completo de productos**
    * **Validaciones de negocio** (precios positivos, nombres únicos, etc.)
    * **Filtros y paginación**
    * **Estadísticas del inventario**
    * **Documentación interactiva**
    
    ### Reglas de negocio implementadas:
    
    1. ✅ **Validación de campos obligatorios**: Todos los campos requeridos deben estar presentes
    2. ✅ **Unicidad**: Los nombres y códigos de productos deben ser únicos
    3. ✅ **Rangos válidos**: 
       - Precio debe ser > 0
       - Stock debe ser >= 0
    4. ✅ **Estado por defecto**: Los productos se crean activos por defecto
    
    ### Tecnologías utilizadas:
    
    - **Framework**: FastAPI
    - **Base de Datos**: PostgreSQL
    - **ORM**: SQLAlchemy
    - **Validación**: Pydantic
    - **Migraciones**: Alembic
    - **Contenedores**: Docker & Docker Compose
    """,
    version="1.0.0",
    contact={
        "name": "Equipo de Desarrollo",
        "email": "soporte@inventario.com",
    },
    license_info={
        "name": "MIT",
    },
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar los orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Manejadores de errores personalizados
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    """Manejador de excepciones HTTP."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "status_code": exc.status_code
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Manejador de errores de validación."""
    errors = []
    for error in exc.errors():
        field = " -> ".join(str(loc) for loc in error["loc"])
        message = error["msg"]
        errors.append(f"{field}: {message}")
    
    return JSONResponse(
        status_code=422,
        content={
            "error": True,
            "message": "Error de validación",
            "details": errors,
            "status_code": 422
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Manejador de excepciones generales."""
    logger.error(f"Error no controlado: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "message": "Error interno del servidor",
            "status_code": 500
        },
    )


# Incluir los routers
app.include_router(producto.router)


# Endpoint raíz
@app.get(
    "/",
    tags=["General"],
    summary="Información de la API",
    description="Retorna información básica sobre la API"
)
async def root():
    """Endpoint de bienvenida."""
    return {
        "mensaje": "Bienvenido al Sistema de Gestión de Inventario",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "productos": "/productos",
            "estadisticas": "/productos/stats/resumen"
        }
    }


# Endpoint de salud
@app.get(
    "/health",
    tags=["General"],
    summary="Estado de la API",
    description="Verifica que la API esté funcionando correctamente"
)
async def health_check():
    """Endpoint para verificar el estado de la aplicación."""
    try:
        # Verificar conexión a la base de datos
        from app.database.db import SessionLocal
        from sqlalchemy import text
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        
        return {
            "status": "healthy",
            "database": "connected",
            "service": "Sistema de Gestión de Inventario"
        }
    except Exception as e:
        logger.error(f"Error en health check: {str(e)}")
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "database": "disconnected",
                "error": str(e)
            }
        )


# Evento de inicio
@app.on_event("startup")
async def startup_event():
    """Evento que se ejecuta al iniciar la aplicación."""
    logger.info("🚀 Iniciando Sistema de Gestión de Inventario...")
    logger.info("📚 Documentación disponible en: http://localhost:8000/docs")
    logger.info("📖 ReDoc disponible en: http://localhost:8000/redoc")


# Evento de cierre
@app.on_event("shutdown")
async def shutdown_event():
    """Evento que se ejecuta al cerrar la aplicación."""
    logger.info("🛑 Cerrando Sistema de Gestión de Inventario...")
