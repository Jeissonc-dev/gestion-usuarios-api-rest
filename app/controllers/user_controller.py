"""
Controlador/Router para endpoints de usuarios
Capa de frontera - Maneja requests HTTP y responses
"""
from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr, Field
from typing import List
import logging

from ..services.user_service import UserService
from ..repositories.user_repository import UserRepository
from ..database.connection import get_db_connection
from ..exceptions.custom_exceptions import (
    UserNotFoundException,
    DuplicateEmailException,
    ValidationException,
    DatabaseException
)


logger = logging.getLogger(__name__)

# Crear router
router = APIRouter(
    prefix="/api/usuarios",
    tags=["usuarios"]
)


# ============ Esquemas Pydantic para Request/Response ============

class UsuarioCreateRequest(BaseModel):
    """Esquema para crear un usuario."""
    nombre: str = Field(..., min_length=3, max_length=100, description="Nombre del usuario")
    email: EmailStr = Field(..., description="Email único del usuario")
    password: str = Field(..., min_length=6, max_length=100, description="Contraseña del usuario")
    rol: str = Field(..., description="Rol del usuario (ej: admin, usuario)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "nombre": "Juan Pérez",
                "email": "juan.perez@example.com",
                "password": "password123",
                "rol": "usuario"
            }
        }


class UsuarioUpdateRequest(BaseModel):
    """Esquema para actualizar un usuario."""
    nombre: str = Field(..., min_length=3, max_length=100, description="Nombre del usuario")
    email: EmailStr = Field(..., description="Email del usuario")
    rol: str = Field(..., description="Rol del usuario")
    
    class Config:
        json_schema_extra = {
            "example": {
                "nombre": "Juan Pérez Actualizado",
                "email": "juan.perez@example.com",
                "rol": "admin"
            }
        }


class UsuarioResponse(BaseModel):
    """Esquema de respuesta para un usuario."""
    id: int
    nombre: str
    email: str
    rol: str
    fecha_creacion: str
    fecha_actualizacion: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "nombre": "Juan Pérez",
                "email": "juan.perez@example.com",
                "rol": "usuario",
                "fecha_creacion": "2025-12-26T12:00:00",
                "fecha_actualizacion": "2025-12-26T12:00:00"
            }
        }


class MensajeResponse(BaseModel):
    """Esquema para mensajes de respuesta."""
    mensaje: str
    id: int = None


# ============ Dependency Injection ============

def get_user_service() -> UserService:
    """
    Obtiene una instancia del servicio de usuarios.
    Dependency injection para FastAPI.
    """
    db_conn = get_db_connection()
    user_repo = UserRepository(db_conn)
    return UserService(user_repo)


# ============ Endpoints ============

@router.post(
    "/",
    response_model=UsuarioResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Crear usuario",
    description="Crea un nuevo usuario en el sistema"
)
def crear_usuario(
    request: UsuarioCreateRequest,
    user_service: UserService = Depends(get_user_service)
):
    """
    Crea un nuevo usuario.
    
    Args:
        request: Datos del usuario a crear
        user_service: Servicio de usuarios (inyectado)
    
    Returns:
        UsuarioResponse: Usuario creado
    
    Raises:
        HTTPException 400: Datos inválidos
        HTTPException 409: Email duplicado
        HTTPException 500: Error del servidor
    """
    try:
        usuario = user_service.crear_usuario(
            nombre=request.nombre,
            email=request.email,
            password=request.password,
            rol=request.rol
        )
        
        logger.info(f"Usuario creado via API: {usuario.email}")
        return usuario.to_dict()
        
    except ValidationException as e:
        logger.warning(f"Validación fallida al crear usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": e.message}
        )
    except DuplicateEmailException as e:
        logger.warning(f"Email duplicado al crear usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error": e.message}
        )
    except DatabaseException as e:
        logger.error(f"Error de base de datos al crear usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Error interno del servidor"}
        )


@router.get(
    "/",
    response_model=List[UsuarioResponse],
    summary="Listar usuarios",
    description="Obtiene la lista de todos los usuarios"
)
def listar_usuarios(
    user_service: UserService = Depends(get_user_service)
):
    """
    Lista todos los usuarios.
    
    Args:
        user_service: Servicio de usuarios (inyectado)
    
    Returns:
        List[UsuarioResponse]: Lista de usuarios
    
    Raises:
        HTTPException 500: Error del servidor
    """
    try:
        usuarios = user_service.listar_usuarios()
        return [usuario.to_dict() for usuario in usuarios]
        
    except DatabaseException as e:
        logger.error(f"Error de base de datos al listar usuarios: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Error al acceder a la base de datos"}
        )


@router.get(
    "/{user_id}",
    response_model=UsuarioResponse,
    summary="Obtener usuario",
    description="Obtiene un usuario específico por su ID"
)
def obtener_usuario(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
):
    """
    Obtiene un usuario por ID.
    
    Args:
        user_id: ID del usuario
        user_service: Servicio de usuarios (inyectado)
    
    Returns:
        UsuarioResponse: Usuario encontrado
    
    Raises:
        HTTPException 404: Usuario no encontrado
        HTTPException 500: Error del servidor
    """
    try:
        usuario = user_service.obtener_usuario_por_id(user_id)
        return usuario.to_dict()
        
    except UserNotFoundException as e:
        logger.warning(f"Usuario no encontrado: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": e.message}
        )
    except DatabaseException as e:
        logger.error(f"Error de base de datos al obtener usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Error interno del servidor"}
        )


@router.put(
    "/{user_id}",
    response_model=UsuarioResponse,
    summary="Actualizar usuario",
    description="Actualiza los datos de un usuario existente"
)
def actualizar_usuario(
    user_id: int,
    request: UsuarioUpdateRequest,
    user_service: UserService = Depends(get_user_service)
):
    """
    Actualiza un usuario existente.
    
    Args:
        user_id: ID del usuario a actualizar
        request: Nuevos datos del usuario
        user_service: Servicio de usuarios (inyectado)
    
    Returns:
        UsuarioResponse: Usuario actualizado
    
    Raises:
        HTTPException 400: Datos inválidos
        HTTPException 404: Usuario no encontrado
        HTTPException 409: Email duplicado
        HTTPException 500: Error del servidor
    """
    try:
        usuario = user_service.actualizar_usuario(
            user_id=user_id,
            nombre=request.nombre,
            email=request.email,
            rol=request.rol
        )
        
        logger.info(f"Usuario actualizado via API: ID {user_id}")
        return usuario.to_dict()
        
    except UserNotFoundException as e:
        logger.warning(f"Usuario no encontrado al actualizar: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": e.message}
        )
    except ValidationException as e:
        logger.warning(f"Validación fallida al actualizar usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={"error": e.message}
        )
    except DuplicateEmailException as e:
        logger.warning(f"Email duplicado al actualizar usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={"error": e.message}
        )
    except DatabaseException as e:
        logger.error(f"Error de base de datos al actualizar usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Error interno del servidor"}
        )


@router.delete(
    "/{user_id}",
    response_model=MensajeResponse,
    summary="Eliminar usuario",
    description="Elimina un usuario del sistema"
)
def eliminar_usuario(
    user_id: int,
    user_service: UserService = Depends(get_user_service)
):
    """
    Elimina un usuario.
    
    Args:
        user_id: ID del usuario a eliminar
        user_service: Servicio de usuarios (inyectado)
    
    Returns:
        MensajeResponse: Confirmación de eliminación
    
    Raises:
        HTTPException 404: Usuario no encontrado
        HTTPException 500: Error del servidor
    """
    try:
        resultado = user_service.eliminar_usuario(user_id)
        
        if resultado:
            logger.info(f"Usuario eliminado via API: ID {user_id}")
            return {
                "mensaje": "Usuario eliminado exitosamente",
                "id": user_id
            }
        else:
            raise DatabaseException("No se pudo eliminar el usuario")
        
    except UserNotFoundException as e:
        logger.warning(f"Usuario no encontrado al eliminar: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": e.message}
        )
    except DatabaseException as e:
        logger.error(f"Error al eliminar usuario: {e.message}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"error": "Error al eliminar usuario"}
        )
