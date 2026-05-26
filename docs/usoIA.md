# Memoria de uso de Inteligencia Artificial

Este documento registra el uso de IA durante el desarrollo del backend de la práctica 2. La IA se utilizó como asistente de diseño, implementación y revisión, pero las decisiones finales se validaron contra el enunciado y el contrato real que consume el frontend.

## Prompt 1: analizar el enunciado y el frontend existente

**Prompt usado**

> En este repositorio se encuentra el frontend de la primera práctica, que no debe modificarse. Lee el PDF de la práctica 2, revisa los servicios del frontend y se consciente sobre qué endpoints debe exponer el backend Python para mantener compatibilidad.

**Resultado útil**

La IA identificó que el frontend consume:

- `POST /api/login`, esperando `{ token }`.
- `GET /productos`.
- `POST /productos`.
- `PUT /productos/{id}`.
- `DELETE /productos/{id}`.

También detectó que el frontend decodifica el JWT en cliente y espera encontrar `id`, `username` y `role` dentro del payload.

**Refinamiento**

El primer análisis era demasiado genérico y proponía rutas REST más habituales como `/api/products`. Se refinó el prompt pidiendo explícitamente respetar las URLs exactas del frontend para no modificar la lógica de consumo de API.

## Prompt 2: diseñar arquitectura por capas

**Prompt usado**

> Diseña una arquitectura FastAPI para productos y usuarios con rutas, servicios, repositorios, modelos SQLAlchemy, esquemas Pydantic, JWT y SQLite. La lógica de negocio no puede vivir en el archivo principal ni en los routers.

**Resultado útil**

Se propuso separar el backend en:

- `api/routes`: controladores HTTP.
- `services`: reglas de negocio.
- `repositories`: acceso a base de datos.
- `models`: tablas SQLAlchemy.
- `schemas`: validación Pydantic.
- `core`: configuración, seguridad y errores.
- `db`: sesión, engine y seed inicial.

**Refinamiento**

La primera versión mezclaba comprobaciones de existencia y duplicados dentro de los routers. Se corrigió moviendo esas decisiones a los servicios, dejando los routers como capa fina de entrada/salida HTTP.

## Prompt 3: autenticación JWT compatible

**Prompt usado**

> Implementa autenticación JWT para FastAPI compatible con un frontend que llama a `/api/login` y decodifica el token en cliente para leer `id`, `username` y `role`.

**Resultado útil**

Se generó una estrategia con:

- `POST /api/login`.
- Hash de contraseña.
- Payload JWT con `sub`, `id`, `username`, `role`, `iat` y `exp`.
- Dependencia `get_current_user`.
- Dependencia `require_admin`.

**Refinamiento**

El primer resultado usaba solo `sub` en el payload. Eso rompía el perfil del frontend, porque la pantalla lee directamente `authService.data.user?.username`, `role` e `id` tras decodificar el token. Se añadió explícitamente esa información al JWT.

## Error o alucinación detectada

La IA propuso inicialmente usar una lista en memoria para productos y usuarios porque era más rápida de enseñar en un ejemplo. Ese enfoque era incorrecto para esta práctica por dos motivos:

1. El enunciado prohíbe persistencia simulada mediante arrays, JSON o texto plano.
2. El patrón repositorio quedaba vacío de valor real si no encapsulaba acceso a una base de datos.

**Corrección aplicada**

Se sustituyó la propuesta por SQLite con SQLAlchemy. Los routers no acceden a SQLAlchemy directamente; lo hacen mediante servicios y repositorios. Así se cumple la persistencia real y se mantiene la separación de responsabilidades.

## Decisiones manuales relevantes

- Se eligió FastAPI porque integra validación Pydantic y respuestas `422` automáticas.
- Se usó SQLite para minimizar configuración y facilitar la corrección de la práctica.
- Se implementó hashing con `hashlib.pbkdf2_hmac` para evitar guardar contraseñas en claro sin introducir una dependencia adicional de bcrypt.
- Se dejó `GET /productos` disponible para cualquier usuario autenticado y las mutaciones de productos para `admin`.
- Se añadió CRUD completo de usuarios bajo `/usuarios`, restringido a administradores, más `/usuarios/me` para consultar el perfil autenticado.

## Comprobación final

La estructura final cumple:

- Backend Python con FastAPI.
- Capas separadas: rutas, servicios, repositorios, modelos y esquemas.
- JWT compatible con el frontend Svelte.
- Endpoints de productos con el mismo contrato de la práctica anterior.
- Validación estricta con Pydantic.
- Manejo global de excepciones de negocio.
- Persistencia real con SQLite y SQLAlchemy.
