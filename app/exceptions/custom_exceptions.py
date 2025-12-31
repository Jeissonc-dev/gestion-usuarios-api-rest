"""
Excepciones personalizadas para el sistema de gestión de usuarios
"""


class UserNotFoundException(Exception):
    """
    Excepción lanzada cuando no se encuentra un usuario en el sistema.
    """
    def __init__(self, message: str = "Usuario no encontrado"):
        self.message = message
        super().__init__(self.message)


class DuplicateEmailException(Exception):
    """
    Excepción lanzada cuando se intenta crear/actualizar un usuario
    con un email que ya existe en el sistema.
    """
    def __init__(self, message: str = "El email ya está registrado"):
        self.message = message
        super().__init__(self.message)


class ValidationException(Exception):
    """
    Excepción lanzada cuando los datos de entrada no cumplen
    con las validaciones requeridas.
    """
    def __init__(self, message: str = "Error de validación"):
        self.message = message
        super().__init__(self.message)


class DatabaseException(Exception):
    """
    Excepción lanzada cuando ocurre un error al interactuar
    con la base de datos.
    """
    def __init__(self, message: str = "Error de base de datos"):
        self.message = message
        super().__init__(self.message)
