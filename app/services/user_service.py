"""
Capa de servicio - Lógica de negocio para gestión de usuarios
"""
from typing import List, Optional
import logging
import bcrypt

from ..models.user import Usuario
from ..repositories.user_repository import UserRepository
from ..exceptions.custom_exceptions import (
    UserNotFoundException,
    DuplicateEmailException,
    ValidationException
)


logger = logging.getLogger(__name__)


class UserService:
    """
    Servicio que implementa la lógica de negocio para gestión de usuarios.
    Coordina las operaciones entre el controlador y el repositorio.
    """
    
    def __init__(self, user_repository: UserRepository):
        """
        Constructor del servicio.
        
        Args:
            user_repository: Repositorio de usuarios
        """
        self.user_repository = user_repository
    
    def crear_usuario(self, nombre: str, email: str, password: str, rol: str) -> Usuario:
        """
        Crea un nuevo usuario en el sistema.
        
        Args:
            nombre: Nombre del usuario
            email: Email del usuario
            password: Contraseña en texto plano
            rol: Rol del usuario
        
        Returns:
            Usuario: Usuario creado
        
        Raises:
            ValidationException: Si los datos no son válidos
            DuplicateEmailException: Si el email ya está registrado
        """
        # Validar datos
        self.validar_datos_usuario(nombre, email, password)
        
        # Verificar email único
        if not self.verificar_email_unico(email):
            logger.warning(f"Intento de crear usuario con email duplicado: {email}")
            raise DuplicateEmailException(f"El email {email} ya está registrado")
        
        # Hashear contraseña
        password_hash = self._hashear_password(password)
        
        # Crear usuario
        usuario = Usuario(
            nombre=nombre,
            email=email,
            password=password_hash,
            rol=rol
        )
        
        # Guardar en base de datos
        usuario_creado = self.user_repository.crear(usuario)
        logger.info(f"Usuario creado exitosamente: {usuario_creado.email}")
        
        return usuario_creado
    
    def listar_usuarios(self) -> List[Usuario]:
        """
        Obtiene la lista de todos los usuarios.
        
        Returns:
            List[Usuario]: Lista de usuarios
        """
        usuarios = self.user_repository.buscar_todos()
        logger.info(f"Listado de {len(usuarios)} usuarios")
        return usuarios
    
    def obtener_usuario_por_id(self, user_id: int) -> Usuario:
        """
        Obtiene un usuario por su ID.
        
        Args:
            user_id: ID del usuario
        
        Returns:
            Usuario: Usuario encontrado
        
        Raises:
            UserNotFoundException: Si el usuario no existe
        """
        usuario = self.user_repository.buscar_por_id(user_id)
        
        if usuario is None:
            logger.warning(f"Usuario no encontrado: ID {user_id}")
            raise UserNotFoundException(f"No se encontró usuario con ID {user_id}")
        
        return usuario
    
    def actualizar_usuario(self, user_id: int, nombre: str, email: str, rol: str) -> Usuario:
        """
        Actualiza los datos de un usuario existente.
        
        Args:
            user_id: ID del usuario a actualizar
            nombre: Nuevo nombre
            email: Nuevo email
            rol: Nuevo rol
        
        Returns:
            Usuario: Usuario actualizado
        
        Raises:
            UserNotFoundException: Si el usuario no existe
            ValidationException: Si los datos no son válidos
            DuplicateEmailException: Si el email ya está registrado
        """
        # Verificar que el usuario existe
        usuario_actual = self.obtener_usuario_por_id(user_id)
        
        # Validar datos (sin password en actualización)
        self.validar_datos_usuario(nombre, email, password=None)
        
        # Si cambió el email, verificar que sea único
        if email != usuario_actual.email:
            if self.user_repository.existe_email(email, exclude_id=user_id):
                logger.warning(f"Intento de actualizar con email duplicado: {email}")
                raise DuplicateEmailException(f"El email {email} ya está registrado")
        
        # Actualizar datos
        usuario_actual.actualizar_datos(nombre, email, rol)
        
        # Guardar cambios
        usuario_actualizado = self.user_repository.actualizar(user_id, usuario_actual)
        logger.info(f"Usuario actualizado: ID {user_id}")
        
        return usuario_actualizado
    
    def eliminar_usuario(self, user_id: int) -> bool:
        """
        Elimina un usuario del sistema.
        
        Args:
            user_id: ID del usuario a eliminar
        
        Returns:
            bool: True si se eliminó correctamente
        
        Raises:
            UserNotFoundException: Si el usuario no existe
        """
        # Verificar que el usuario existe
        self.obtener_usuario_por_id(user_id)
        
        # Eliminar
        resultado = self.user_repository.eliminar(user_id)
        
        if resultado:
            logger.info(f"Usuario eliminado: ID {user_id}")
        else:
            logger.error(f"No se pudo eliminar usuario: ID {user_id}")
        
        return resultado
    
    def validar_datos_usuario(
        self,
        nombre: str,
        email: str,
        password: Optional[str] = None
    ) -> bool:
        """
        Valida los datos de un usuario.
        
        Args:
            nombre: Nombre a validar
            email: Email a validar
            password: Contraseña a validar (opcional, se omite en actualizaciones)
        
        Returns:
            bool: True si los datos son válidos
        
        Raises:
            ValidationException: Si hay errores de validación
        """
        errores = []
        
        # Validar nombre
        if not nombre or len(nombre.strip()) == 0:
            errores.append("El nombre es obligatorio")
        elif len(nombre) < 3:
            errores.append("El nombre debe tener al menos 3 caracteres")
        elif len(nombre) > 100:
            errores.append("El nombre no puede exceder 100 caracteres")
        
        # Validar email
        if not email or len(email.strip()) == 0:
            errores.append("El email es obligatorio")
        else:
            # Crear usuario temporal para validar formato
            temp_usuario = Usuario(nombre="temp", email=email, password="temp", rol="temp")
            if not temp_usuario.validar_email():
                errores.append("El formato del email no es válido")
        
        # Validar password (solo si se proporciona, ej: en creación)
        if password is not None:
            if not password or len(password.strip()) == 0:
                errores.append("La contraseña es obligatoria")
            elif len(password) < 6:
                errores.append("La contraseña debe tener al menos 6 caracteres")
            elif len(password) > 100:
                errores.append("La contraseña no puede exceder 100 caracteres")
        
        if errores:
            mensaje_error = "; ".join(errores)
            logger.warning(f"Errores de validación: {mensaje_error}")
            raise ValidationException(mensaje_error)
        
        return True
    
    def verificar_email_unico(self, email: str) -> bool:
        """
        Verifica si un email es único en el sistema.
        
        Args:
            email: Email a verificar
        
        Returns:
            bool: True si el email es único, False si ya existe
        """
        return not self.user_repository.existe_email(email)
    
    def _hashear_password(self, password: str) -> str:
        """
        Hashea una contraseña usando bcrypt.
        
        Args:
            password: Contraseña en texto plano
        
        Returns:
            str: Contraseña hasheada
        """
        # Generar salt y hashear
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password.encode('utf-8'), salt)
        return password_hash.decode('utf-8')
    
    def verificar_password(self, password: str, password_hash: str) -> bool:
        """
        Verifica si una contraseña coincide con su hash.
        
        Args:
            password: Contraseña en texto plano
            password_hash: Hash almacenado
        
        Returns:
            bool: True si la contraseña es correcta
        """
        return bcrypt.checkpw(
            password.encode('utf-8'),
            password_hash.encode('utf-8')
        )
