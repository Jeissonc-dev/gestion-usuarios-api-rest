# 🚀 API REST - Sistema de Gestión de Usuarios

Sistema de gestión de usuarios implementado como API REST con **FastAPI**, **MySQL** y arquitectura backend en capas.

## 📋 Descripción

API REST profesional para operaciones CRUD (Crear, Leer, Actualizar, Eliminar) de usuarios, siguiendo mejores prácticas de arquitectura de software con separación clara de responsabilidades.

### ✨ Características Principales

- ✅ **API REST completa** con FastAPI
- ✅ **Arquitectura en capas** (Controllers, Services, Repositories, Models)
- ✅ **Base de datos MySQL** con conexión persistente
- ✅ **Validaciones robustas** a nivel de servicio
- ✅ **Seguridad**: Hashing de contraseñas con bcrypt
- ✅ **Manejo de errores** personalizado con excepciones específicas
- ✅ **Documentación automática** con Swagger UI
- ✅ **Pool de conexiones** para mejor rendimiento
- ✅ **Logging** completo de operaciones

## 🏗️ Arquitectura

El proyecto sigue una **arquitectura en capas**:

```
┌─────────────────────────────────────┐
│    Controllers (Frontera)           │  ← API REST Endpoints
├─────────────────────────────────────┤
│    Services (Lógica de Negocio)     │  ← Validaciones y Reglas
├─────────────────────────────────────┤
│    Repositories (Acceso a Datos)    │  ← Queries SQL
├─────────────────────────────────────┤
│    Models (Entidades de Dominio)    │  ← Objetos de Negocio
└─────────────────────────────────────┘
            ↓
    ┌─────────────────┐
    │  MySQL Database │
    └─────────────────┘
```

## 📂 Estructura del Proyecto

```
GestioUsuariosAPI_Rest/
├── app/
│   ├── __init__.py
│   ├── controllers/          # Capa de presentación (API endpoints)
│   │   ├── __init__.py
│   │   └── user_controller.py
│   ├── services/             # Lógica de negocio
│   │   ├── __init__.py
│   │   └── user_service.py
│   ├── repositories/         # Acceso a datos
│   │   ├── __init__.py
│   │   └── user_repository.py
│   ├── models/               # Entidades de dominio
│   │   ├── __init__.py
│   │   └── user.py
│   ├── database/             # Gestión de BD
│   │   ├── __init__.py
│   │   └── connection.py
│   ├── exceptions/           # Excepciones personalizadas
│   │   ├── __init__.py
│   │   └── custom_exceptions.py
│   └── config/               # Configuración
│       ├── __init__.py
│       └── settings.py
├── tests/                    # Pruebas unitarias
│   └── __init__.py
├── main.py                   # Aplicación principal
├── requirements.txt          # Dependencias
├── .env.example              # Plantilla de variables de entorno
├── .gitignore               # Archivos a ignorar en Git
├── database_schema.sql       # Script SQL de la BD
└── README.md                 # Este archivo
```

## 🔧 Requisitos Previos

- Python 3.8 o superior
- MySQL 8.0 o superior
- pip (gestor de paquetes de Python)

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd GestioUsuariosAPI_Rest
```

### 2. Crear entorno virtual

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos

```bash
# Conectar a MySQL
mysql -u root -p

# Ejecutar el script de creación
source database_schema.sql
# O en Windows:
mysql -u root -p < database_schema.sql
```

### 5. Configurar variables de entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar .env con tus credenciales
# Modificar: DB_USER, DB_PASSWORD, DB_HOST, etc.
```

### 6. Ejecutar la aplicación

```bash
python main.py
```

La API estará disponible en: `http://localhost:8000`

## 📚 Documentación de la API

### Swagger UI (interactiva)
🔗 http://localhost:8000/docs

### ReDoc (alternativa)
🔗 http://localhost:8000/redoc

## 🔌 Endpoints Disponibles

### **GET** `/api/usuarios`
Lista todos los usuarios

**Respuesta:** `200 OK`
```json
[
  {
    "id": 1,
    "nombre": "Juan Pérez",
    "email": "juan.perez@example.com",
    "rol": "usuario",
    "fecha_creacion": "2025-12-26T12:00:00",
    "fecha_actualizacion": "2025-12-26T12:00:00"
  }
]
```

### **GET** `/api/usuarios/{id}`
Obtiene un usuario específico

**Respuesta:** `200 OK` | `404 Not Found`

### **POST** `/api/usuarios`
Crea un nuevo usuario

**Body:**
```json
{
  "nombre": "Juan Pérez",
  "email": "juan.perez@example.com",
  "password": "password123",
  "rol": "usuario"
}
```

**Respuesta:** `201 Created` | `400 Bad Request` | `409 Conflict`

### **PUT** `/api/usuarios/{id}`
Actualiza un usuario existente

**Body:**
```json
{
  "nombre": "Juan Pérez Actualizado",
  "email": "juan.perez@example.com",
  "rol": "admin"
}
```

**Respuesta:** `200 OK` | `400 Bad Request` | `404 Not Found` | `409 Conflict`

### **DELETE** `/api/usuarios/{id}`
Elimina un usuario

**Respuesta:** `200 OK` | `404 Not Found`

## 🧪 Pruebas con Postman

1. Importar colección de Postman (crear archivo `postman_collection.json`)
2. Configurar variable de entorno `base_url` = `http://localhost:8000`
3. Ejecutar requests según los endpoints documentados

## 📊 Diagramas UML

El proyecto incluye diagramas UML completos en formato PlantUML:

- `class_diagram.puml` - Diagrama de clases
- `use_case_diagram.puml` - Casos de uso
- `sequence_create_user.puml` - Secuencia: Crear usuario
- `sequence_list_users.puml` - Secuencia: Listar usuarios
- `sequence_update_user.puml` - Secuencia: Actualizar usuario
- `sequence_delete_user.puml` - Secuencia: Eliminar usuario

Ver `README_DIAGRAMS.md` para más detalles.

## 🔐 Seguridad

- ✅ Contraseñas hasheadas con bcrypt (nunca se almacenan en texto plano)
- ✅ Validación de datos de entrada
- ✅ Protección SQL injection mediante queries parametrizadas
- ✅ Manejo seguro de excepciones
- ✅ CORS configurable

## 📝 Validaciones Implementadas

- ✅ Email único en el sistema
- ✅ Formato de email válido
- ✅ Campos obligatorios (nombre, email, password, rol)
- ✅ Longitud mínima/máxima de campos
- ✅ Verificación de existencia antes de actualizar/eliminar

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|-----------|---------|-----------|
| Python | 3.8+ | Lenguaje base |
| FastAPI | 0.109.0 | Framework web |
| MySQL | 8.0+ | Base de datos |
| Pydantic | 2.5.3 | Validación de datos |
| bcrypt | 4.1.2 | Hashing de contraseñas |
| uvicorn | 0.27.0 | Servidor ASGI |

## 📖 Patrones de Diseño

- **Repository Pattern**: Abstracción de acceso a datos
- **Service Layer**: Lógica de negocio centralizada
- **Dependency Injection**: Gestión de dependencias con FastAPI
- **DTO Pattern**: Esquemas Pydantic para transferencia de datos

## 🚀 Próximos Pasos / Mejoras

- [ ] Autenticación JWT
- [ ] Paginación en listado de usuarios
- [ ] Filtros y búsqueda avanzada
- [ ] Soft delete (borrado lógico)
- [ ] Tests unitarios e integración
- [ ] Migraciones de base de datos (Alembic)
- [ ] Rate limiting
- [ ] Cache con Redis

## 🤝 Contribución

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es un ejemplo de arquitectura backend.

## 👨‍💻 Autor

Jeissonc-dev - Arquitectura en Capas

---

**⭐ Si este proyecto te fue útil, considera darle una estrella!**
