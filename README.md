# Bug Report Analyzer

API REST que evalúa automáticamente la calidad de reportes de bugs usando un modelo de lenguaje (LLM), aplicando criterios de QA y devolviendo un score, los elementos faltantes y una versión mejorada del reporte.

## ¿Por qué existe este proyecto?

Un buen reporte de bug es clave para que un equipo pueda reproducir y corregir un problema. Pero muchos reportes llegan incompletos: "no funciona el login", sin pasos, sin ambiente, sin evidencia. Este proyecto nació para evaluar automáticamente la calidad de un reporte según criterios estándar de QA, detectar qué le falta y reescribirlo de forma profesional, combinando criterio de testing con IA.

## ¿Qué hace?

- Recibe un reporte de bug en texto a través de una API REST
- Lo evalúa contra 8 elementos de un buen reporte (título, descripción, pasos de reproducción, ambiente, resultado esperado, resultado observado, evidencia, severidad)
- Devuelve un **score de calidad (0–100)**
- Lista los **elementos presentes** y los **faltantes**
- Genera una **versión mejorada y profesional** del reporte
- Usa un enfoque **LLM-as-a-Judge**: el modelo actúa como evaluador según los criterios definidos

## Ejemplo

**Entrada (reporte pobre):**
```json
{ "texto": "no funciona el login" }
```

**Salida:**
```json
{
  "score": 20,
  "elementos_presentes": ["Título claro y descriptivo"],
  "elementos_faltantes": ["Descripción del problema", "Pasos de reproducción numerados", "Ambiente", "Resultado esperado", "Resultado observado", "Evidencia", "Severidad o prioridad"],
  "reporte_mejorado": "El login no funciona correctamente. Al intentar iniciar sesión, el sistema muestra un error inesperado."
}
```

Un reporte bien escrito obtiene un score alto (90+) y casi ningún elemento faltante, demostrando que el sistema distingue correctamente la calidad.

## Tecnologías

- **Python**
- **FastAPI** — framework de la API REST
- **Uvicorn** — servidor ASGI
- **Pydantic** — validación de datos de entrada
- **Ollama + Qwen 2.5 Coder 7B** — modelo de lenguaje local

## Requisitos previos

Requiere [Ollama](https://ollama.com) corriendo localmente con el modelo Qwen 2.5 Coder.

```bash
ollama pull qwen2.5-coder:7b
```

## Instalación

```bash
git clone https://github.com/estefanymoramellado/bug-report-analyzer.git
cd bug-report-analyzer
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Uso

Asegúrate de que Ollama esté corriendo, luego levanta la API:

```bash
uvicorn app.main:app --reload
```

Abre la documentación interactiva en tu navegador:
http://127.0.0.1:8000/docs

Desde ahí puedes probar el endpoint `POST /analyze-bug` enviando un reporte de bug.

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Health check |
| POST | `/analyze-bug` | Evalúa un reporte de bug y devuelve score, elementos faltantes y versión mejorada |

## Limitaciones conocidas

- La evaluación depende de un modelo local; respuestas pueden variar ligeramente entre ejecuciones
- El modelo debe devolver JSON válido; respuestas mal formadas pueden requerir manejo adicional
- Ollama debe estar corriendo antes de iniciar la API