# React + Vite

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

Currently, two official plugins are available:

- [@vitejs/plugin-react](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react) uses [Oxc](https://oxc.rs)
- [@vitejs/plugin-react-swc](https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react-swc) uses [SWC](https://swc.rs/)

## React Compiler

The React Compiler is not enabled on this template because of its impact on dev & build performances. To add it, see [this documentation](https://react.dev/learn/react-compiler/installation).

## Expanding the ESLint configuration

If you are developing a production application, we recommend using TypeScript with type-aware lint rules enabled. Check out the [TS template](https://github.com/vitejs/vite/tree/main/packages/create-vite/template-react-ts) for information on how to integrate TypeScript and [`typescript-eslint`](https://typescript-eslint.io) in your project.

# Agente de Soporte Académico con RAG

Proyecto de un agente de soporte integrado en una página web simulada del **Instituto de Educación Básica por Cooperativa Cantón Copepé**.

El sistema incluye una página web institucional y un chat embebido que responde preguntas sobre información del instituto, trámites, inscripción, reglamento interno y preguntas frecuentes.

## Tecnologías utilizadas

- Python
- FastAPI
- React
- Vite
- LangChain
- Groq
- FAISS
- HuggingFace Embeddings

## Funcionalidades principales

- Página web simulada de un instituto por cooperativa.
- Chat embebido en la parte inferior derecha.
- Base de conocimiento propia en archivos Markdown.
- Chunking de documentos.
- Generación de embeddings.
- Vector store con FAISS.
- Retrieval para recuperar información relevante.
- Uso de un LLM para generar respuestas.
- Memoria conversacional básica.
- Tool adicional para consultar el horario institucional.
- Manejo de preguntas fuera del dominio sin inventar información.

## Estructura del proyecto

```text
Agente-Soporte/
├── backend/
│   ├── main.py
│   ├── rag_agent.py
│   ├── requirements.txt
│   ├── .env
│   └── knowledge_base/
│       ├── sitio.md
│       ├── reglamento.md
│       ├── preguntas_frecuentes.md
│       └── tramites.md
│
└── frontend/
    └── src/
        ├── App.jsx
        └── styles.css