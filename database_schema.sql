-- ============================================
-- Script SQL para crear la base de datos
-- Sistema de Gestión de Usuarios
-- ============================================

-- Crear base de datos (si no existe)
CREATE DATABASE IF NOT EXISTS gestion_usuarios_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Usar la base de datos
USE gestion_usuarios_db;

-- Eliminar tabla si existe (para desarrollo)
-- DROP TABLE IF EXISTS usuarios;

-- ============================================
-- Tabla: usuarios
-- ============================================

CREATE TABLE IF NOT EXISTS usuarios (
    -- Identificador único
    id INT AUTO_INCREMENT PRIMARY KEY,
    
    -- Información básica del usuario
    nombre VARCHAR(100) NOT NULL COMMENT 'Nombre completo del usuario',
    email VARCHAR(255) NOT NULL UNIQUE COMMENT 'Email único del usuario',
    password VARCHAR(255) NOT NULL COMMENT 'Contraseña hasheada con bcrypt',
    rol VARCHAR(50) NOT NULL COMMENT 'Rol del usuario (admin, usuario, etc)',
    
    -- Timestamps
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP COMMENT 'Fecha de creación del registro',
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT 'Fecha de última actualización',
    
    -- Índices
    INDEX idx_email (email),
    INDEX idx_rol (rol),
    INDEX idx_fecha_creacion (fecha_creacion)
    
) ENGINE=InnoDB 
  DEFAULT CHARSET=utf8mb4 
  COLLATE=utf8mb4_unicode_ci
  COMMENT='Tabla de usuarios del sistema';


-- ============================================
-- Datos de prueba (opcional)
-- ============================================

-- Insertar usuarios de ejemplo
-- Nota: Las contraseñas deberían ser hasheadas por la aplicación
-- Estos son solo ejemplos para testing

INSERT INTO usuarios (nombre, email, password, rol) VALUES
('Administrador Sistema', 'admin@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYzS1tcVzua', 'admin'),
('Juan Pérez', 'juan.perez@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYzS1tcVzua', 'usuario'),
('María García', 'maria.garcia@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYzS1tcVzua', 'usuario'),
('Carlos López', 'carlos.lopez@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYzS1tcVzua', 'moderador')
ON DUPLICATE KEY UPDATE nombre=nombre;

-- Nota: Todas las contraseñas de ejemplo son: "password123"


-- ============================================
-- Verificar creación
-- ============================================

-- Ver estructura de la tabla
DESCRIBE usuarios;

-- Ver usuarios creados
SELECT id, nombre, email, rol, fecha_creacion FROM usuarios;


-- ============================================
-- Consultas útiles para mantenimiento
-- ============================================

-- Contar usuarios por rol
-- SELECT rol, COUNT(*) as total FROM usuarios GROUP BY rol;

-- Ver usuarios creados en las últimas 24 horas
-- SELECT * FROM usuarios WHERE fecha_creacion >= NOW() - INTERVAL 24 HOUR;

-- Buscar usuarios por email (parcial)
-- SELECT * FROM usuarios WHERE email LIKE '%example%';
