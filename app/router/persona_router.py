from fastapi import APIRouter, HTTPException

# controladores para esta ruta
from app.controller.persona_controller import PersonaController

# esquemas (entidades) para esta ruta
from app.schema.persona_schema import ListaPersonaRespuesta, PersonaRegistro, PersonaRespuesta

router = APIRouter(prefix="/api/persona", tags=["persona"])
persona_controller = PersonaController()

@router.post("/", response_model=PersonaRespuesta, status_code=201)
async def crear_persona(persona: PersonaRegistro) -> PersonaRespuesta:
    return persona_controller.crear_persona(persona)

@router.get("/", response_model=ListaPersonaRespuesta)
async def listar_todas_las_personas() -> ListaPersonaRespuesta:
    datos = persona_controller.listar_todo()
    return ListaPersonaRespuesta(listaPersonas=datos)

@router.get("/{persona_id}", response_model=PersonaRespuesta)
async def buscar_persona_por_id(persona_id: int) -> PersonaRespuesta:
    try:
        persona = persona_controller.buscar_persona_por_id(persona_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

    return persona