from app.model.persona_repository import PersonaRepository
from app.schema.persona_schema import PersonaRegistro, PersonaRespuesta

# controlador para manejar logica de negocio de personas
class PersonaController:
    def __init__(self) -> None:
        self.persona_repository = PersonaRepository()

    def crear_persona(self, persona: PersonaRegistro) -> PersonaRespuesta:
        return self.persona_repository.guardar_persona(persona)

    def listar_todo(self) -> list[PersonaRespuesta]:
        return self.persona_repository.listar_todo_persona()

    def buscar_persona_por_id(self, persona_id: int) -> PersonaRespuesta:
        if persona_id < 1:
            raise ValueError("El ID de la persona debe ser un número entero positivo.")

        persona_encontrada = self.persona_repository.buscar_persona_por_id(persona_id)

        if persona_encontrada is None:
            raise Exception(f"No se encontró ninguna persona con el ID: {persona_id}")

        return persona_encontrada