# P2_PrograWeb2

Frontend Svelte 5 de la práctica 1 y backend Python de la práctica 2.

El frontend se mantiene sin cambios. El backend nuevo expone el mismo contrato HTTP que consume la aplicación Svelte y añade autenticación JWT, validación con Pydantic, arquitectura por capas y persistencia real con SQLite + SQLAlchemy.

## Estructura

```text
P2_PrograWeb2/
├── frontend/             # Aplicación Svelte 5 original
├── backend/
│   ├── app/
│   │   ├── api/          # Rutas y dependencias HTTP
│   │   ├── core/         # Configuración, seguridad y excepciones
│   │   ├── db/           # Sesión, engine y seed inicial
│   │   ├── models/       # Modelos SQLAlchemy
│   │   ├── repositories/ # Acceso a datos
│   │   ├── schemas/      # Esquemas Pydantic
│   │   └── services/     # Lógica de negocio
│   └── requirements.txt
└── docs/
    └── usoIA.md
```

## Diagrama de arquitectura

```mermaid
flowchart LR
    A["Frontend Svelte 5"] -->|"fetch + JWT"| B["FastAPI routers"]
    B --> C["Services"]
    C --> D["Repositories"]
    D --> E[("SQLite")]
    B --> F["Pydantic schemas"]
    B --> G["JWT dependencies"]
    G --> H["Security helpers"]
```

## Instalación del backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --port 3000
```

En Linux/macOS:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 3000
```

La primera ejecución crea automáticamente la base de datos SQLite en `backend/data/app.db` y carga datos iniciales.

## Ejecutar frontend

En otra terminal:

```bash
cd frontend
npm install
npm run dev
```

El frontend debe abrirse normalmente en `http://localhost:5173` y consume el backend en `http://localhost:3000`.

## Usuarios iniciales

| Usuario | Contraseña | Rol |
| --- | --- | --- |
| `admin` | `admin123` | `admin` |
| `usuario` | `usuario123` | `user` |

## Endpoints principales

### Autenticación

`POST /api/login`

```json
{
  "username": "admin",
  "password": "admin123"
}
```

Respuesta:

```json
{
  "token": "jwt..."
}
```

El JWT incluye `id`, `username` y `role`, que es exactamente lo que lee el frontend al decodificar el token.

### Productos

| Método | Ruta | Rol necesario | Descripción |
| --- | --- | --- | --- |
| `GET` | `/productos` | `user` o `admin` | Lista productos |
| `POST` | `/productos` | `admin` | Crea producto |
| `PUT` | `/productos/{id}` | `admin` | Actualiza producto |
| `DELETE` | `/productos/{id}` | `admin` | Borra producto |

Ejemplo de producto:

```json
{
  "nombre": "Teclado mecánico",
  "precio": 89.99,
  "activo": true
}
```

### Usuarios

| Método | Ruta | Rol necesario | Descripción |
| --- | --- | --- | --- |
| `GET` | `/usuarios/me` | `user` o `admin` | Perfil del usuario autenticado |
| `GET` | `/usuarios` | `admin` | Lista usuarios |
| `POST` | `/usuarios` | `admin` | Crea usuario |
| `GET` | `/usuarios/{id}` | `admin` | Obtiene usuario |
| `PUT` | `/usuarios/{id}` | `admin` | Actualiza usuario |
| `DELETE` | `/usuarios/{id}` | `admin` | Borra usuario |

En el frontend, el menú `Usuarios` solo aparece para cuentas con rol `admin`. Desde esa pantalla se pueden crear usuarios nuevos con rol `admin` o `user`.

## Validación y errores

FastAPI y Pydantic devuelven automáticamente `422 Unprocessable Entity` cuando el JSON no cumple el esquema.

Las excepciones de negocio se transforman en respuestas unificadas:

```json
{
  "error": "authorization_error",
  "message": "Se requiere rol admin para esta operación",
  "detail": "Se requiere rol admin para esta operación"
}
```

## Documentación sobre IA

La memoria de uso de Inteligencia Artificial está en [docs/uso-ia.md](docs/usoIA.md).

## Smoke test del backend

Con el entorno virtual activado:

```bash
cd backend
python scripts/smoke_test.py
```

El script levanta una instancia temporal en `127.0.0.1:3010`, comprueba login, JWT, listado, creación y borrado de productos, y después la cierra.
