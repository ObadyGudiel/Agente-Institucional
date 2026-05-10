import os
from typing import List, Dict

from dotenv import load_dotenv

from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool

load_dotenv()


@tool
def consultar_horario() -> str:
    """Devuelve el horario oficial de atención del Instituto por Cooperativa Cantón Copepé."""
    return (
        "El horario de atención administrativa es de lunes a viernes de 13:00 a 17:00 horas. "
        "La jornada de clases es de lunes a viernes de 13:00 a 18:00 horas."
    )


class AgenteSoporteRAG:
    def __init__(self):
        self.historial: List[Dict[str, str]] = []

        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0
        )

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = self.crear_vectorstore()

    def crear_vectorstore(self):
        loader = DirectoryLoader(
            "knowledge_base",
            glob="**/*.md",
            loader_cls=TextLoader,
            loader_kwargs={"encoding": "utf-8"}
        )

        documentos = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(documentos)

        vectorstore = FAISS.from_documents(chunks, self.embeddings)

        return vectorstore

    def recuperar_contexto(self, pregunta: str) -> str:
        resultados = self.vectorstore.similarity_search(pregunta, k=3)
        contexto = "\n\n".join([doc.page_content for doc in resultados])
        return contexto

    def responder(self, pregunta: str) -> str:
        pregunta_lower = pregunta.lower()

        if "horario" in pregunta_lower or "atienden" in pregunta_lower or "jornada" in pregunta_lower:
            contexto_tool = consultar_horario.invoke({})
        else:
            contexto_tool = ""

        contexto = self.recuperar_contexto(pregunta)

        historial_texto = ""
        for mensaje in self.historial[-6:]:
            historial_texto += f"{mensaje['rol']}: {mensaje['contenido']}\n"

        system_prompt = f"""
Eres un asistente virtual de soporte del Instituto de Educación Básica por Cooperativa Cantón Copepé.

Tu tarea es responder preguntas sobre:
- información general del instituto,
- inscripción y reinscripción,
- trámites estudiantiles,
- preguntas frecuentes,
- reglamento interno,
- jornada de clases,
- reuniones de padres de familia,
- modalidad por cooperativa.

Usa únicamente el contexto recuperado, la información obtenida desde tools y el historial conversacional.
No inventes información.

Si la pregunta está fuera del dominio de la institución, responde exactamente:
"No tengo información suficiente sobre ese tema porque mi base de conocimiento está limitada al Instituto de Educación Básica por Cooperativa Cantón Copepé."

Contexto recuperado:
{contexto}

Información obtenida desde tool:
{contexto_tool}

Historial de conversación:
{historial_texto}
"""

        mensajes = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=pregunta)
        ]

        respuesta = self.llm.invoke(mensajes).content

        self.historial.append({"rol": "Usuario", "contenido": pregunta})
        self.historial.append({"rol": "Agente", "contenido": respuesta})

        return respuesta


agente = AgenteSoporteRAG()