from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag_agent import agente

app = FastAPI(title="Agente de Soporte RAG - Instituto por Cooperativa")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PreguntaRequest(BaseModel):
    pregunta: str


class RespuestaResponse(BaseModel):
    respuesta: str


@app.get("/")
def inicio():
    return {
        "mensaje": "API del Agente de Soporte RAG funcionando correctamente"
    }


@app.post("/chat", response_model=RespuestaResponse)
def chat(request: PreguntaRequest):
    respuesta = agente.responder(request.pregunta)
    return {"respuesta": respuesta}