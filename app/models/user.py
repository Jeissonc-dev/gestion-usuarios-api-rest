"""
Modelo de dominio - Entidad Usuario
Representa un usuario en el sistema
"""
from datetime import datetime
from typing import Optional
import re


class Usuario:
    """
    Entidad de dominio que representa un usuario del sistema.
    
    Atributos:
        id: Identificador único del usuario
        nombre: Nombre completo del usuario
        email: Correo electrónico (único en el sistema)
        password: Contraseña hasheada
        rol: Rol del usuario (admin, usuario, etc.)
        fecha_creacion: Fecha y hora de creación del registro
        fecha_actualizacion: Fecha y hora de última actualización
    """
    
    def __init__(
        self,
        nombre: str,
        email: str,
        password: str,
        rol: str,
        id: Optional[int] = None,
        fecha_creacion: Optional[datetime] = None,
        fecha_actualizacion: Optional[datetime] = None
    ):
        """
        Constructor de la entidad Usuario.
        
        Args:
            nombre: Nombre del usuario
            email: Email del usuario
            password: Contraseña (será hasheada)
            rol: Rol del usuario
            id: ID del usuario (opcional, se asigna al crear en BD)
            fecha_creacion: Fecha de creación (opcional)
            fecha_actualizacion: Fecha de actualización (opcional)
        """
        self.id = id
        self.nombre = nombre
        self.email = email
        self.password = password
        self.rol = rol
        self.fecha_creacion = fecha_creacion or datetime.now()
        self.fecha_actualizacion = fecha_actualizacion or datetime.now()
    
    def to_dict(self) -> dict:
        """
        Convierte la entidad a un diccionario.
        NO incluye la contraseña por seguridad.
        
        Returns:
            dict: Representación del usuario como diccionario
        """
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "rol": self.rol,
            "fecha_creacion": self.fecha_creacion.isoformat() if self.fecha_creacion else None,
            "fecha_actualizacion": self.fecha_actualizacion.isoformat() if self.fecha_actualizacion else None
        }
    
    def validar_email(self) -> bool:
        """
        Valida el formato del email usando expresión regular.
        
        Returns:
            bool: True si el email es válido, False en caso contrario
        """
        patron_email = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(patron_email, self.email))
    
    def actualizar_datos(self, nombre: str, email: str, rol: str) -> None:
        """
        Actualiza los datos del usuario.
        
        Args:
            nombre: Nuevo nombre
            email: Nuevo email
            rol: Nuevo rol
        """
        self.nombre = nombre
        self.email = email
        self.rol = rol
        self.fecha_actualizacion = datetime.now()
    
    def __repr__(self) -> str:
        """Representación en string del usuario."""
        return f"Usuario(id={self.id}, nombre='{self.nombre}', email='{self.email}', rol='{self.rol}')"
    
    def __str__(self) -> str:
        """String legible del usuario."""
        return f"{self.nombre} ({self.email}) - {self.rol}"
