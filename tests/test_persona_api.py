from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.router.persona_router import persona_controller

# pruebas unitarias para la api de personas
@pytest.fixture()
def client(tmp_path: Path) -> TestClient:
    archivo_db = tmp_path / "personas.json"
    archivo_db.write_text('{"data": []}', encoding="utf-8")
    persona_controller.persona_repository.file_path = archivo_db
    return TestClient(app)


def test_get_personas_retorna_lista_vacia(client: TestClient) -> None:
    response = client.get("/api/persona/")

    assert response.status_code == 200
    assert response.json() == {"listaPersonas": []}


def test_post_persona_guarda_persona(client: TestClient) -> None:
    payload = {
        "nombre": "Carlos",
        "apellido": "Ramirez",
        "edad": 29,
        "clave": 123456,
    }

    response = client.post("/api/persona/", json=payload)

    assert response.status_code == 201
    assert response.json() == {"nombre": "Carlos", "apellido": "Ramirez", "id": 1}


def test_get_personas_retorna_datos_guardados(client: TestClient) -> None:
    payload = {
        "nombre": "Ana",
        "apellido": "Lopez",
        "edad": 34,
        "clave": 789101,
    }

    post_response = client.post("/api/persona/", json=payload)
    assert post_response.status_code == 201

    response = client.get("/api/persona/")

    assert response.status_code == 200
    assert response.json() == {"listaPersonas": [{"nombre": "Ana", "apellido": "Lopez", "id": 1}]}


def test_get_personas_retorna_dos_personas_guardadas(client: TestClient) -> None:
    primera_persona = {
        "nombre": "Luisa",
        "apellido": "Perez",
        "edad": 31,
        "clave": 11111,
    }
    segunda_persona = {
        "nombre": "Jorge",
        "apellido": "Garcia",
        "edad": 22,
        "clave": 22222,
    }

    respuesta_primera = client.post("/api/persona/", json=primera_persona)
    respuesta_segunda = client.post("/api/persona/", json=segunda_persona)

    assert respuesta_primera.status_code == 201
    assert respuesta_segunda.status_code == 201

    response = client.get("/api/persona/")

    assert response.status_code == 200
    assert response.json() == {
        "listaPersonas": [
            {"nombre": "Luisa", "apellido": "Perez", "id": 1},
            {"nombre": "Jorge", "apellido": "Garcia", "id": 2},
        ]
    }


def test_post_persona_rechaza_nombre_vacio(client: TestClient) -> None:
    payload = {
        "nombre": "  ",
        "apellido": "Valido",
        "edad": 25,
        "clave": 33333,
    }

    response = client.post("/api/persona/", json=payload)

    assert response.status_code == 422
    assert any(error["loc"][-1] == "nombre" for error in response.json()["detail"])


def test_post_persona_rechaza_apellido_vacio(client: TestClient) -> None:
    payload = {
        "nombre": "Nombre",
        "apellido": "   ",
        "edad": 25,
        "clave": 44444,
    }

    response = client.post("/api/persona/", json=payload)

    assert response.status_code == 422
    assert any(error["loc"][-1] == "apellido" for error in response.json()["detail"])


def test_post_persona_rechaza_datos_invalidos(client: TestClient) -> None:
    invalid_payloads = [
        ("nombre", {"nombre": " ", "apellido": "Perez", "edad": 20, "clave": 55555}),
        ("apellido", {"nombre": "Luis", "apellido": " ", "edad": 20, "clave": 55555}),
        ("edad", {"nombre": "Luis", "apellido": "Perez", "edad": -1, "clave": 55555}),
        ("clave", {"nombre": "Luis", "apellido": "Perez", "edad": 20, "clave": -9}),
    ]

    for expected_field, payload in invalid_payloads:
        response = client.post("/api/persona/", json=payload)

        assert response.status_code == 422
        assert any(error["loc"][-1] == expected_field for error in response.json()["detail"])


def test_get_persona_por_id_retorna_persona(client: TestClient) -> None:
    payload = {
        "nombre": "Laura",
        "apellido": "Mendez",
        "edad": 40,
        "clave": 87654,
    }
    client.post("/api/persona/", json=payload)

    response = client.get("/api/persona/1")

    assert response.status_code == 200
    assert response.json() == {"nombre": "Laura", "apellido": "Mendez", "id": 1}


def test_get_persona_por_id_no_encontrada_retorna_error_esquema(client: TestClient) -> None:
    response = client.get("/api/persona/99")

    assert response.status_code == 404
    assert response.json() == {"detail": "No se encontró ninguna persona con el ID: 99"}


def test_get_persona_por_id_invalido_retorna_error_esquema(client: TestClient) -> None:
    response = client.get("/api/persona/-1")

    assert response.status_code == 400
    assert response.json() == {"detail": "El ID de la persona debe ser un número entero positivo."}