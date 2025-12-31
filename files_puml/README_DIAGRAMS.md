# Sistema de Gestión de Usuarios - Diagramas UML

## 📋 Descripción General

Este documento contiene todos los diagramas UML para el sistema de gestión de usuarios implementado como API REST con FastAPI y MySQL, siguiendo una arquitectura backend por capas.

## 🏗️ Arquitectura del Sistema

El sistema sigue una **arquitectura en capas** que separa claramente las responsabilidades:

1. **Capa de Frontera (Controllers/Routers)**: Maneja las peticiones HTTP y respuestas
2. **Capa de Lógica de Negocio (Services)**: Implementa validaciones y reglas de negocio
3. **Capa de Acceso a Datos (Repository/DAO)**: Gestiona la interacción con la base de datos MySQL
4. **Capa de Dominio (Entities)**: Define las entidades del sistema

---

## 📊 Diagramas Disponibles

### 1. Diagrama de Clases
**Archivo**: [class_diagram.puml](file:///C:/Users/HP/OneDrive/Desktop/GestioUsuariosAPI_Rest/class_diagram.puml)

Muestra la estructura completa del sistema con:
- **Usuario**: Entidad de dominio con atributos (id, nombre, email, password, rol) y métodos
- **UserController**: Capa de frontera que expone endpoints REST
- **UserService**: Lógica de negocio, validaciones y coordinación
- **UserRepository**: Acceso a datos y queries SQL
- **DatabaseConnection**: Gestión de conexiones a MySQL
- **Excepciones personalizadas**: UserNotFoundException, DuplicateEmailException, ValidationException

**Relaciones clave**:
- Controller → Service → Repository → Database
- Dependencias bien definidas siguiendo principios SOLID

### 2. Diagrama de Casos de Uso
**Archivo**: [use_case_diagram.puml](file:///C:/Users/HP/OneDrive/Desktop/GestioUsuariosAPI_Rest/use_case_diagram.puml)

Representa las funcionalidades del sistema:
- **Actor**: Cliente API (Administrador)
- **Casos de uso principales**:
  - Crear Usuario (POST /api/usuarios)
  - Listar Usuarios (GET /api/usuarios)
  - Obtener Usuario (GET /api/usuarios/{id})
  - Actualizar Usuario (PUT /api/usuarios/{id})
  - Eliminar Usuario (DELETE /api/usuarios/{id})
- **Casos de uso incluidos**:
  - Validar Datos
  - Verificar Email Único
  - Autenticar Request

### 3. Diagrama de Secuencia - Crear Usuario
**Archivo**: [sequence_create_user.puml](file:///C:/Users/HP/OneDrive/Desktop/GestioUsuariosAPI_Rest/sequence_create_user.puml)

Flujo completo de creación de usuario:
1. Cliente envía POST con datos del usuario
2. Controller valida el request
3. Service valida datos (formato, campos obligatorios)
4. Service verifica unicidad del email
5. Service hashea la contraseña
6. Repository ejecuta INSERT en MySQL
7. Respuesta HTTP 201 Created con datos del usuario creado

**Casos de error contemplados**:
- HTTP 400: Datos inválidos
- HTTP 409: Email duplicado

### 4. Diagrama de Secuencia - Listar Usuarios
**Archivo**: [sequence_list_users.puml](file:///C:/Users/HP/OneDrive/Desktop/GestioUsuariosAPI_Rest/sequence_list_users.puml)

Flujo de listado de usuarios:
1. Cliente envía GET
2. Service solicita todos los usuarios
3. Repository ejecuta SELECT en MySQL
4. Mapeo de resultados a objetos Usuario
5. Serialización a JSON (sin contraseñas)
6. Respuesta HTTP 200 con lista de usuarios

**Casos contemplados**:
- Lista vacía: retorna array vacío
- Error de BD: HTTP 500

### 5. Diagrama de Secuencia - Actualizar Usuario
**Archivo**: [sequence_update_user.puml](file:///C:/Users/HP/OneDrive/Desktop/GestioUsuariosAPI_Rest/sequence_update_user.puml)

Flujo de actualización:
1. Cliente envía PUT con ID y datos a actualizar
2. Service verifica que el usuario existe
3. Service valida nuevos datos
4. Si el email cambió, verifica unicidad
5. Repository ejecuta UPDATE en MySQL
6. Respuesta HTTP 200 con datos actualizados

**Casos de error**:
- HTTP 404: Usuario no encontrado
- HTTP 400: Datos inválidos
- HTTP 409: Email duplicado

### 6. Diagrama de Secuencia - Eliminar Usuario
**Archivo**: [sequence_delete_user.puml](file:///C:/Users/HP/OneDrive/Desktop/GestioUsuariosAPI_Rest/sequence_delete_user.puml)

Flujo de eliminación:
1. Cliente envía DELETE con ID
2. Service verifica que el usuario existe
3. Repository ejecuta DELETE en MySQL
4. Respuesta HTTP 200 confirmando eliminación

**Casos de error**:
- HTTP 404: Usuario no encontrado
- HTTP 500: Error al eliminar

---

## 🔑 Características Clave del Diseño

### Validaciones Implementadas
- ✅ Formato de email válido
- ✅ Campos obligatorios (nombre, email, password, rol)
- ✅ Unicidad del email
- ✅ Verificación de existencia antes de actualizar/eliminar

### Seguridad
- 🔒 Hashing de contraseñas antes de almacenar
- 🔒 Contraseñas nunca se retornan en responses
- 🔒 Validación de datos de entrada

### Respuestas HTTP Estándar
- **200 OK**: Operación exitosa (GET, PUT, DELETE)
- **201 Created**: Usuario creado exitosamente
- **400 Bad Request**: Datos inválidos
- **404 Not Found**: Usuario no existe
- **409 Conflict**: Email duplicado
- **500 Internal Server Error**: Error del servidor/BD

### Separación de Responsabilidades
- **Controllers**: Solo manejo de HTTP (requests/responses)
- **Services**: Toda la lógica de negocio y validaciones
- **Repository**: Solo acceso a datos y SQL
- **Entities**: Representación del dominio

---

## 🛠️ Tecnologías Utilizadas

- **Framework**: FastAPI (Python)
- **Base de Datos**: MySQL
- **Arquitectura**: Backend en capas (Layered Architecture)
- **Patrones**: Repository Pattern, Service Layer, Dependency Injection

---

## 📝 Cómo Visualizar los Diagramas

Para visualizar los diagramas PlantUML puedes usar:

1. **PlantUML Online Server**: https://www.plantuml.com/plantuml/uml/
2. **VS Code Extension**: PlantUML extension
3. **IntelliJ IDEA**: PlantUML integration plugin
4. **Comando local**: 
   ```bash
   java -jar plantuml.jar *.puml
   ```

---

## 📂 Estructura de Archivos

```
GestioUsuariosAPI_Rest/
├── class_diagram.puml              # Diagrama de clases
├── use_case_diagram.puml           # Diagrama de casos de uso
├── sequence_create_user.puml       # Secuencia: Crear usuario
├── sequence_list_users.puml        # Secuencia: Listar usuarios
├── sequence_update_user.puml       # Secuencia: Actualizar usuario
├── sequence_delete_user.puml       # Secuencia: Eliminar usuario
└── README_DIAGRAMS.md              # Este archivo
```

---

## 🎯 Próximos Pasos Recomendados

Una vez revisados los diagramas, se recomienda:

1. ✅ Validar que la arquitectura cumpla con los requisitos
2. ✅ Implementar el código siguiendo estos diagramas
3. ✅ Crear el esquema de base de datos MySQL
4. ✅ Desarrollar pruebas unitarias para cada capa
5. ✅ Implementar la API REST con FastAPI
6. ✅ Probar los endpoints con Postman

---

**Documentación generada el**: 2025-10-26  
**Sistema**: API REST de Gestión de Usuarios  
**Arquitecto**: Jeissonc-dev - Arquitectura en Capas
