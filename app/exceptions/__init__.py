"""Paquete de excepciones personalizadas."""
from .custom_exceptions import (
    UserNotFoundException,
    DuplicateEmailException,
    ValidationException,
    DatabaseException
)

__all__ = [
    'UserNotFoundException',
    'DuplicateEmailException',
    'ValidationException',
    'DatabaseException'
]
