import json
from pathlib import Path

from app.schema.persona_schema import PersonaEntidad, PersonaRegistro, PersonaRespuesta

# repository para manejar las personas en un archivo json como base de datos
class PersonaRepository:
    def __init__(self) -> None:
        # Asegurar que el directorio y el archivo existen
        # Si no, crearlos en la raiz del proyecto
        self.file_path = Path(__file__).resolve().parents[2] / "db" / "personas.json"
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists() or self.file_path.read_text(encoding="utf-8").strip() == "":
            self.file_path.write_text("{\"data\": []}", encoding="utf-8")

    def guardar_persona(self, persona: PersonaRegistro) -> PersonaRespuesta:
        personas_actuales = self._listar_todo_entidad_persona()
        nuevo_id = max((persona_item.id for persona_item in personas_actuales), default=0) + 1

        nueva_persona = PersonaEntidad(
            id=nuevo_id,
            nombre=persona.nombre,
            apellido=persona.apellido,
            edad=persona.edad,
            clave=persona.clave,
        )
        personas_actuales.append(nueva_persona)
        self._escribir_todo(personas_actuales)

        return self._entity_to_respuesta(nueva_persona)

    def listar_todo_persona(self) -> list[PersonaRespuesta]:
        personas = self._listar_todo_entidad_persona()
        return [self._entity_to_respuesta(persona) for persona in personas]

    def buscar_persona_por_id(self, persona_id: int) -> PersonaRespuesta | None:
        personas = self._listar_todo_entidad_persona()
        for persona in personas:
            if persona.id == persona_id:
                return self._entity_to_respuesta(persona)
        return None

    def _listar_todo_entidad_persona(self) -> list[PersonaEntidad]:
        contenido_db = self.file_path.read_text(encoding="utf-8").strip()
        if not contenido_db:
            return []

        contenido_db_json = json.loads(contenido_db)
        contenido_db_json_data = contenido_db_json.get("data", [])
        lista_personas: list[PersonaEntidad] = []

        for item in contenido_db_json_data:
            lista_personas.append(PersonaEntidad.model_validate(item))

        return lista_personas

    def _entity_to_respuesta(self, entidad: PersonaEntidad) -> PersonaRespuesta:
        return PersonaRespuesta(
            nombre=entidad.nombre,
            apellido=entidad.apellido,
            id=entidad.id,
        )

    def _escribir_todo(self, records: list[PersonaEntidad]) -> None:
        payload = {"data": [record.model_dump(mode="json", by_alias=True) for record in records]}
        self.file_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")