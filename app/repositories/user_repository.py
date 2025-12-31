"""
Repositorio de acceso a datos para la entidad Usuario
Implementa el patrón Repository/DAO
"""
from typing import List, Optional
import logging
from mysql.connector import Error

from ..models.user import Usuario
from ..database.connection import DatabaseConnection
from ..exceptions.custom_exceptions import DatabaseException


logger = logging.getLogger(__name__)


class UserRepository:
    """
    Repositorio para gestionar el acceso a datos de usuarios.
    Responsable de todas las operaciones CRUD en la base de datos.
    """
    
    def __init__(self, db_connection: DatabaseConnection):
        """
        Constructor del repositorio.
        
        Args:
            db_connection: Instancia de conexión a la base de datos
        """
        self.db_connection = db_connection
    
    def crear(self, usuario: Usuario) -> Usuario:
        """
        Inserta un nuevo usuario en la base de datos.
        
        Args:
            usuario: Objeto Usuario a crear
        
        Returns:
            Usuario: Usuario creado con ID asignado
        
        Raises:
            DatabaseException: Si hay error al insertar
        """
        query = """
            INSERT INTO usuarios (nombre, email, password, rol, fecha_creacion, fecha_actualizacion)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (
            usuario.nombre,
            usuario.email,
            usuario.password,
            usuario.rol,
            usuario.fecha_creacion,
            usuario.fecha_actualizacion
        )
        
        try:
            connection = self.db_connection.obtener_conexion()
            cursor = connection.cursor()
            cursor.execute(query, params)
            connection.commit()
            
            # Obtener el ID generado
            usuario.id = cursor.lastrowid
            cursor.close()
            
            logger.info(f"Usuario creado con ID: {usuario.id}")
            return usuario
            
        except Error as e:
            logger.error(f"Error al crear usuario: {e}")
            raise DatabaseException(f"Error al crear usuario: {str(e)}")
    
    def buscar_por_id(self, user_id: int) -> Optional[Usuario]:
        """
        Busca un usuario por su ID.
        
        Args:
            user_id: ID del usuario a buscar
        
        Returns:
            Usuario: Usuario encontrado o None si no existe
        
        Raises:
            DatabaseException: Si hay error en la consulta
        """
        query = """
            SELECT id, nombre, email, password, rol, fecha_creacion, fecha_actualizacion
            FROM usuarios
            WHERE id = %s
        """
        
        try:
            result = self.db_connection.ejecutar_query(query, (user_id,), fetch=True)
            
            if result and len(result) > 0:
                row = result[0]
                return self._mapear_a_usuario(row)
            return None
            
        except Error as e:
            logger.error(f"Error al buscar usuario por ID {user_id}: {e}")
            raise DatabaseException(f"Error al buscar usuario: {str(e)}")
    
    def buscar_todos(self) -> List[Usuario]:
        """
        Obtiene todos los usuarios de la base de datos.
        
        Returns:
            List[Usuario]: Lista de usuarios
        
        Raises:
            DatabaseException: Si hay error en la consulta
        """
        query = """
            SELECT id, nombre, email, password, rol, fecha_creacion, fecha_actualizacion
            FROM usuarios
            ORDER BY fecha_creacion DESC
        """
        
        try:
            result = self.db_connection.ejecutar_query(query, fetch=True)
            
            usuarios = []
            if result:
                for row in result:
                    usuarios.append(self._mapear_a_usuario(row))
            
            logger.info(f"Se encontraron {len(usuarios)} usuarios")
            return usuarios
            
        except Error as e:
            logger.error(f"Error al listar usuarios: {e}")
            raise DatabaseException(f"Error al listar usuarios: {str(e)}")
    
    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        """
        Busca un usuario por su email.
        
        Args:
            email: Email del usuario a buscar
        
        Returns:
            Usuario: Usuario encontrado o None si no existe
        
        Raises:
            DatabaseException: Si hay error en la consulta
        """
        query = """
            SELECT id, nombre, email, password, rol, fecha_creacion, fecha_actualizacion
            FROM usuarios
            WHERE email = %s
        """
        
        try:
            result = self.db_connection.ejecutar_query(query, (email,), fetch=True)
            
            if result and len(result) > 0:
                row = result[0]
                return self._mapear_a_usuario(row)
            return None
            
        except Error as e:
            logger.error(f"Error al buscar usuario por email {email}: {e}")
            raise DatabaseException(f"Error al buscar usuario: {str(e)}")
    
    def actualizar(self, user_id: int, usuario: Usuario) -> Usuario:
        """
        Actualiza un usuario existente.
        
        Args:
            user_id: ID del usuario a actualizar
            usuario: Objeto Usuario con los nuevos datos
        
        Returns:
            Usuario: Usuario actualizado
        
        Raises:
            DatabaseException: Si hay error al actualizar
        """
        query = """
            UPDATE usuarios
            SET nombre = %s, email = %s, rol = %s, fecha_actualizacion = %s
            WHERE id = %s
        """
        params = (
            usuario.nombre,
            usuario.email,
            usuario.rol,
            usuario.fecha_actualizacion,
            user_id
        )
        
        try:
            self.db_connection.ejecutar_query(query, params, fetch=False)
            usuario.id = user_id
            
            logger.info(f"Usuario actualizado: ID {user_id}")
            return usuario
            
        except Error as e:
            logger.error(f"Error al actualizar usuario {user_id}: {e}")
            raise DatabaseException(f"Error al actualizar usuario: {str(e)}")
    
    def eliminar(self, user_id: int) -> bool:
        """
        Elimina un usuario de la base de datos.
        
        Args:
            user_id: ID del usuario a eliminar
        
        Returns:
            bool: True si se eliminó correctamente
        
        Raises:
            DatabaseException: Si hay error al eliminar
        """
        query = "DELETE FROM usuarios WHERE id = %s"
        
        try:
            connection = self.db_connection.obtener_conexion()
            cursor = connection.cursor()
            cursor.execute(query, (user_id,))
            connection.commit()
            
            filas_afectadas = cursor.rowcount
            cursor.close()
            
            if filas_afectadas > 0:
                logger.info(f"Usuario eliminado: ID {user_id}")
                return True
            return False
            
        except Error as e:
            logger.error(f"Error al eliminar usuario {user_id}: {e}")
            raise DatabaseException(f"Error al eliminar usuario: {str(e)}")
    
    def existe_email(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """
        Verifica si un email ya existe en la base de datos.
        
        Args:
            email: Email a verificar
            exclude_id: ID de usuario a excluir de la búsqueda (para actualizaciones)
        
        Returns:
            bool: True si el email existe, False en caso contrario
        
        Raises:
            DatabaseException: Si hay error en la consulta
        """
        if exclude_id:
            query = "SELECT COUNT(*) as count FROM usuarios WHERE email = %s AND id != %s"
            params = (email, exclude_id)
        else:
            query = "SELECT COUNT(*) as count FROM usuarios WHERE email = %s"
            params = (email,)
        
        try:
            result = self.db_connection.ejecutar_query(query, params, fetch=True)
            
            if result and len(result) > 0:
                count = result[0].get('count', 0)
                return count > 0
            return False
            
        except Error as e:
            logger.error(f"Error al verificar email {email}: {e}")
            raise DatabaseException(f"Error al verificar email: {str(e)}")
    
    def _mapear_a_usuario(self, row: dict) -> Usuario:
        """
        Mapea un registro de la base de datos a un objeto Usuario.
        
        Args:
            row: Diccionario con los datos del registro
        
        Returns:
            Usuario: Objeto Usuario mapeado
        """
        return Usuario(
            id=row['id'],
            nombre=row['nombre'],
            email=row['email'],
            password=row['password'],
            rol=row['rol'],
            fecha_creacion=row['fecha_creacion'],
            fecha_actualizacion=row['fecha_actualizacion']
        )
