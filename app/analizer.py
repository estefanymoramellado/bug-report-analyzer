import json
import ollama
from app.prompts import SYSTEM_PROMPT


def analizar_bug(reporte_usuario: str) -> dict:
    """
    Recibe un reporte de bug en texto y devuelve la evaluación como diccionario.
    """
    respuesta = ollama.chat(
        model="qwen2.5-coder:7b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": reporte_usuario},
        ],
    )

    contenido = respuesta["message"]["content"]
    
    resultado = json.loads(contenido)

    return resultado