# main.py
# La puerta de entrada: define los endpoints que reciben peticiones.

from fastapi import FastAPI
from pydantic import BaseModel
from app.analizer import analizar_bug

app = FastAPI(title="Bug Report Analyzer")


class BugReport(BaseModel):
    texto: str

@app.get("/")
def home():
    return {"mensaje": "Bug Report Analyzer está funcionando"}


@app.post("/analyze-bug")
def analyze_bug(reporte: BugReport):
    resultado = analizar_bug(reporte.texto)
    return resultado