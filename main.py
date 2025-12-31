"""
Aplicación principal FastAPI - Sistema de Gestión de Usuarios
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
import sys

from app.config.settings import settings
from app.controllers.user_controller import router as user_router
from app.database.connection import get_db_connection


# Configurar logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log')
    ]
)

logger = logging.getLogger(__name__)


# Crear aplicación FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)


# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Registrar routers
app.include_router(user_router)


# Eventos de inicio y cierre
@app.on_event("startup")
async def startup_event():
    """
    Evento ejecutado al iniciar la aplicación.
    Inicializa la conexión a la base de datos.
    """
    logger.info("=" * 50)
    logger.info(f"Iniciando {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info("=" * 50)
    
    try:
        # Inicializar conexión a base de datos
        db_conn = get_db_connection()
        logger.info(f"Conexión a base de datos establecida: {settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}")
        
        # Verificar conexión
        conn = db_conn.conectar()
        logger.info("Conexión a MySQL exitosa")
        db_conn.desconectar()
        
    except Exception as e:
        logger.error(f"Error al inicializar la aplicación: {e}")
        logger.error("La aplicación continuará, pero puede haber problemas de conexión")
    
    logger.info(f"Servidor escuchando en http://{settings.HOST}:{settings.PORT}")
    logger.info(f"Documentación disponible en http://{settings.HOST}:{settings.PORT}/docs")


@app.on_event("shutdown")
async def shutdown_event():
    """
    Evento ejecutado al cerrar la aplicación.
    Cierra las conexiones a la base de datos.
    """
    logger.info("Cerrando aplicación...")
    logger.info("Aplicación cerrada correctamente")


# Endpoint raíz
@app.get("/", tags=["root"])
async def root():
    """
    Endpoint raíz de la API.
    
    Returns:
        dict: Información básica de la API
    """
    return {
        "nombre": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "descripcion": settings.APP_DESCRIPTION,
        "documentacion": "/docs",
        "estado": "activo"
    }


# Health check endpoint
@app.get("/health", tags=["health"])
async def health_check():
    """
    Endpoint para verificar el estado de salud de la API.
    
    Returns:
        dict: Estado de la API y sus componentes
    """
    try:
        # Verificar conexión a base de datos
        db_conn = get_db_connection()
        conn = db_conn.conectar()
        db_conn.desconectar()
        db_status = "conectado"
    except Exception as e:
        logger.error(f"Error en health check: {e}")
        db_status = "error"
    
    return {
        "api": "activo",
        "base_datos": db_status,
        "version": settings.APP_VERSION
    }


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
