"""
Configuración de la aplicación
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Configuración de la aplicación usando variables de entorno.
    """
    
    # Información de la aplicación
    APP_NAME: str = "API REST - Gestión de Usuarios"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "Sistema de gestión de usuarios con arquitectura en capas"
    
    # Configuración del servidor
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    
    # Configuración de base de datos MySQL
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_NAME: str = "gestion_usuarios_db"
    DB_USER: str = "root"
    DB_PASSWORD: str = "password"
    DB_POOL_SIZE: int = 5
    
    # Configuración de logging
    LOG_LEVEL: str = "INFO"
    
    # CORS (opcional)
    CORS_ORIGINS: list = ["*"]
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Instancia global de configuración
settings = Settings()
