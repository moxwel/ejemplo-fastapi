from fastapi import FastAPI

from app.router.persona_router import router as persona_router

app = FastAPI(title="Persona API")

app.include_router(persona_router)

@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de Personas"}