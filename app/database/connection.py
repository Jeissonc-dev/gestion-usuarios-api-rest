"""
Gestión de conexión a la base de datos MySQL
"""
import mysql.connector
from mysql.connector import Error, pooling
from typing import Optional
import logging
from ..config.settings import settings


logger = logging.getLogger(__name__)


class DatabaseConnection:
    """
    Clase para gestionar la conexión a la base de datos MySQL.
    Implementa un pool de conexiones para mejor rendimiento.
    """
    
    def __init__(
        self,
        host: str,
        port: int,
        database: str,
        user: str,
        password: str,
        pool_name: str = "mypool",
        pool_size: int = 5
    ):
        """
        Constructor de la conexión a base de datos.
        
        Args:
            host: Host del servidor MySQL
            port: Puerto del servidor MySQL
            database: Nombre de la base de datos
            user: Usuario de MySQL
            password: Contraseña de MySQL
            pool_name: Nombre del pool de conexiones
            pool_size: Tamaño del pool de conexiones
        """
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.connection: Optional[mysql.connector.MySQLConnection] = None
        self.connection_pool: Optional[pooling.MySQLConnectionPool] = None
        
        # Inicializar pool de conexiones
        self._initialize_pool(pool_name, pool_size)
    
    def _initialize_pool(self, pool_name: str, pool_size: int) -> None:
        """
        Inicializa el pool de conexiones a MySQL.
        
        Args:
            pool_name: Nombre del pool
            pool_size: Tamaño del pool
        """
        try:
            self.connection_pool = mysql.connector.pooling.MySQLConnectionPool(
                pool_name=pool_name,
                pool_size=pool_size,
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password,
                autocommit=False
            )
            logger.info(f"Pool de conexiones creado: {pool_name} (tamaño: {pool_size})")
        except Error as e:
            logger.error(f"Error al crear pool de conexiones: {e}")
            raise
    
    def conectar(self) -> mysql.connector.MySQLConnection:
        """
        Obtiene una conexión del pool.
        
        Returns:
            MySQLConnection: Conexión a la base de datos
        
        Raises:
            Error: Si no se puede obtener una conexión
        """
        try:
            if self.connection_pool:
                self.connection = self.connection_pool.get_connection()
                logger.debug("Conexión obtenida del pool")
                return self.connection
            else:
                raise Error("Pool de conexiones no inicializado")
        except Error as e:
            logger.error(f"Error al conectar a la base de datos: {e}")
            raise
    
    def desconectar(self) -> None:
        """
        Cierra la conexión actual y la devuelve al pool.
        """
        if self.connection and self.connection.is_connected():
            self.connection.close()
            logger.debug("Conexión devuelta al pool")
            self.connection = None
    
    def obtener_conexion(self) -> mysql.connector.MySQLConnection:
        """
        Obtiene la conexión actual o crea una nueva.
        
        Returns:
            MySQLConnection: Conexión activa
        """
        if not self.connection or not self.connection.is_connected():
            return self.conectar()
        return self.connection
    
    def ejecutar_query(
        self,
        query: str,
        params: Optional[tuple] = None,
        fetch: bool = True
    ) -> Optional[list]:
        """
        Ejecuta una consulta SQL.
        
        Args:
            query: Consulta SQL a ejecutar
            params: Parámetros de la consulta (opcional)
            fetch: Si True, retorna los resultados (SELECT), si False no (INSERT/UPDATE/DELETE)
        
        Returns:
            list: Resultados de la consulta si fetch=True, None en caso contrario
        
        Raises:
            Error: Si hay un error al ejecutar la consulta
        """
        connection = None
        cursor = None
        try:
            connection = self.obtener_conexion()
            cursor = connection.cursor(dictionary=True)
            
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            
            if fetch:
                result = cursor.fetchall()
                return result
            else:
                connection.commit()
                return None
                
        except Error as e:
            if connection:
                connection.rollback()
            logger.error(f"Error al ejecutar query: {e}")
            logger.error(f"Query: {query}")
            logger.error(f"Params: {params}")
            raise
        finally:
            if cursor:
                cursor.close()
    
    def __enter__(self):
        """Context manager entry."""
        self.conectar()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.desconectar()


# Instancia global de la conexión (se inicializa en main.py)
db_connection: Optional[DatabaseConnection] = None


def get_db_connection() -> DatabaseConnection:
    """
    Obtiene la instancia global de la conexión a base de datos.
    
    Returns:
        DatabaseConnection: Instancia de conexión
    """
    global db_connection
    if db_connection is None:
        db_connection = DatabaseConnection(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            database=settings.DB_NAME,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD,
            pool_size=settings.DB_POOL_SIZE
        )
    return db_connection
