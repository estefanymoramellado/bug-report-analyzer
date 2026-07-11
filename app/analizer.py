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

    contenido = contenido.strip()
    if contenido.startswith("```"):
        lineas = contenido.split("\n")
        lineas = lineas[1:]
        if lineas and lineas[-1].strip() == "```":
            lineas = lineas[:-1]
        contenido = "\n".join(lineas)

    try:
        resultado = json.loads(contenido)
    except json.JSONDecodeError:
        resultado = {
            "error": "El modelo no devolvió un JSON válido",
            "respuesta_cruda": contenido,
        }

    return resultado