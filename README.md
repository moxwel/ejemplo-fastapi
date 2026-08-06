# Backend basico en FastAPI

Proyecto de ejemplo para aprender FastAPI y tener una base simple para futuros proyectos.

## Ejecutando

Este proyecto está hecho con Python 3.14 y FastAPI. Para ejecutarlo desde la raíz del proyecto:

1. Crea y activa un entorno virtual:

```bash
python3 -m venv venv
source venv/bin/activate  # Linux o macOS
venv\Scripts\activate     # Windows
```

2. Instala dependencias:

```bash
pip install -r requirements.txt
```

3. Inicia la aplicación:

```bash
uvicorn app.main:app --reload
```

4. Abre:

- API REST: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`

Para ejecutar las pruebas:

```bash
pytest
```

# Arquitectura

## Dependencias

En `requirements.txt` se encuentran las dependencias del proyecto. En este caso:

- `fastapi`: Framework web para construir la API REST.
- `uvicorn`: Servidor ASGI para ejecutar FastAPI.
- `pytest`, `pytest-asyncio`: Pruebas automatizadas.
- `requests`, `python-dotenv`: Utilidades de soporte para desarrollo.

## Carpetas

Se sigue una estructura simple tipo Router-Controlador-Repositorio:

- 📥 `app/router`: Endpoints HTTP.
- ⚙️ `app/controller`: Lógica de aplicación.
- 💾 `app/model`: Acceso a datos.
- 📋 `app/schema`: Esquemas Pydantic para request/response.
- 🧪 `tests`: Pruebas unitarias de la API.
- 🗃️ `db`: Persistencia en JSON.

> La comunicación entre capas es desde arriba hacia abajo: router -> controller -> model.

## Configuraciones

La aplicación se expone por defecto en `http://localhost:8000` al ejecutar `uvicorn app.main:app --reload`.

## Base de datos

La base de datos es un archivo JSON: `db/personas.json`.

El endpoint **POST** `/api/persona/` guarda una persona con el siguiente esquema de entrada:

```json
{
  "nombre": "Carlos",
  "apellido": "Ramirez",
  "edad": 29,
  "clave": 123456
}
```

La respuesta devuelve:

```json
{
  "nombre": "Carlos",
  "apellido": "Ramirez",
  "id": 1
}
```

El endpoint **GET** `/api/persona/` devuelve:

```json
{
  "listaPersonas": [
    {
      "nombre": "Carlos",
      "apellido": "Ramirez",
      "id": 1
    }
  ]
}
```

## Swagger/OpenAPI

La documentación OpenAPI se puede acceder en:

- Swagger UI: `http://localhost:8000/docs`

# Notas

## Convención de nombres

| Elemento | Convención | Ejemplo |
|---|---|---|
| Módulos de esquema | `snake_case` + `_schema.py` | `persona_schema.py` |
| Módulos de controlador | `snake_case` + `_controller.py` | `persona_controller.py` |
| Módulos de repositorio | `snake_case` + `_repository.py` | `persona_repository.py` |
| Clases de esquema | `PascalCase` | `PersonaRegistro`, `PersonaRespuesta` |
| Funciones | `snake_case` | `crear_persona`, `listar_todas_las_personas` |
| Endpoints REST | `kebab-case` o minúsculas por segmento | `/api/persona/` |
| Carpetas | `lowercase` | `app/router` |

## Cambio de base de datos

Este proyecto usa un archivo JSON como persistencia para mantenerlo simple.

Si en el futuro quieres usar PostgreSQL, MySQL u otro motor:

1. Reemplaza la lógica de `app/model/persona_repository.py` por un repositorio conectado al motor elegido.
2. Mueve la configuración de conexión a variables de entorno.
3. Mantén `app/schema` y `app/router` para conservar el contrato de la API.
