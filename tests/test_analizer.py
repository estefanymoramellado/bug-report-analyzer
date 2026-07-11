from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    """El endpoint raíz debe responder 200 y confirmar que la API está viva."""
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "mensaje" in respuesta.json()


def test_analyze_bug_requiere_texto():
    """Si no se envía el campo 'texto', la API debe rechazar la petición (422)."""
    respuesta = client.post("/analyze-bug", json={})
    assert respuesta.status_code == 422


def test_analyze_bug_acepta_texto_valido():
    """Con un texto válido, la API debe aceptar la petición (no error de validación)."""
    respuesta = client.post("/analyze-bug", json={"texto": "no funciona el login"})
    assert respuesta.status_code != 422