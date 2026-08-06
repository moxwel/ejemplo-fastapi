from pydantic import BaseModel, ConfigDict, Field, field_validator

# esquemas (entidades) para personas

class PersonaRegistro(BaseModel):
    nombre: str = Field(min_length=1)
    apellido: str = Field(min_length=1)
    edad: int = Field(ge=0)
    clave: int = Field(ge=0)

    @field_validator("nombre", "apellido", mode="before")
    @classmethod
    def _strip_texto(cls, value: str) -> str:
        if isinstance(value, str):
            return value.strip()
        return value

class PersonaEntidad(BaseModel):
    id: int = Field(ge=1)
    nombre: str
    apellido: str
    edad: int
    clave: int

class PersonaRespuesta(BaseModel):
    nombre: str
    apellido: str
    id: int

class ListaPersonaRespuesta(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    lista_personas: list[PersonaRespuesta] = Field(alias="listaPersonas")