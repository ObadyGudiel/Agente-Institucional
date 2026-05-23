# Agente de Soporte Web con RAG

Este proyecto consiste en una aplicación web con un **agente de soporte inteligente** integrado mediante un chat.  
El sistema permite que los usuarios realicen preguntas sobre información de una institución, empresa u organización, y el agente responde utilizando una base de conocimiento propia.

El proyecto utiliza la técnica **RAG** (*Retrieval Augmented Generation*), la cual permite que el agente busque información en documentos internos antes de generar una respuesta. Esto ayuda a que las respuestas sean más precisas y estén basadas en la información cargada dentro del proyecto.

---

## ¿Qué realiza el proyecto?

El proyecto realiza las siguientes funciones principales:

- Muestra una página web con un chat de soporte.
- Permite que el usuario escriba preguntas.
- Envía las preguntas desde el frontend hacia el backend.
- El backend procesa la pregunta utilizando un agente RAG.
- El agente consulta documentos internos ubicados en la carpeta `knowledge_base`.
- Genera una respuesta basada en la información encontrada.
- Devuelve la respuesta al usuario en el chat de la página web.

---

## Tecnologías utilizadas

### Backend

- Python
- FastAPI
- Uvicorn
- LangChain
- OpenAI
- FAISS o sistema de búsqueda vectorial
- python-dotenv

### Frontend

- React
- Vite
- JavaScript
- HTML
- CSS

---

## Estructura del proyecto

```bash
AGENTE-DE-SOPORTE/
│
├── backend/
│   ├── __pycache__/
│   ├── knowledge_base/
│   │   ├── preguntas_frecuentes.md
│   │   ├── reglamento.md
│   │   ├── sitio.md
│   │   └── tramites.md
│   │
│   ├── venv/
│   ├── .env
│   ├── .gitignore
│   ├── main.py
│   ├── rag_agent.py
│   └── requirements.txt
│
├── frontend/
│   ├── node_modules/
│   ├── public/
│   ├── src/
│   ├── .gitignore
│   ├── eslint.config.js
│   ├── index.html
│   ├── package-lock.json
│   ├── package.json
│   ├── README.md
│   └── vite.config.js
│
└── README.md
```

---

## Descripción de carpetas y archivos principales

### `backend/`

Contiene toda la lógica del servidor. Aquí se encuentra la API desarrollada con FastAPI y el agente encargado de procesar las preguntas del usuario.

### `backend/main.py`

Archivo principal del backend. Se encarga de iniciar la aplicación FastAPI, definir las rutas o endpoints y recibir las peticiones enviadas desde el frontend.

### `backend/rag_agent.py`

Contiene la lógica del agente RAG. Este archivo se encarga de buscar información en los documentos internos y generar una respuesta utilizando inteligencia artificial.

### `backend/knowledge_base/`

Contiene los documentos que el agente utiliza como fuente de información.

Los archivos incluidos son:

- `preguntas_frecuentes.md`
- `reglamento.md`
- `sitio.md`
- `tramites.md`

Estos documentos pueden contener información sobre trámites, reglamentos, preguntas frecuentes, servicios, horarios o datos generales de la institución.

### `backend/.env`

Archivo donde se guardan variables de entorno, como la API Key de OpenAI.

Este archivo no debe subirse a GitHub porque contiene información privada.

### `backend/requirements.txt`

Contiene las librerías necesarias para ejecutar el backend.

### `frontend/`

Contiene la parte visual del proyecto. Aquí se encuentra la aplicación web hecha con React y Vite.

### `frontend/src/`

Contiene los componentes y archivos principales de la interfaz web.

### `frontend/package.json`

Contiene las dependencias y scripts necesarios para ejecutar el frontend.

---

## Requisitos previos

Antes de ejecutar el proyecto, se debe tener instalado:

- Python 3.10 o superior
- Node.js
- npm
- Git
- Visual Studio Code

Para verificar si Python está instalado:

```bash
python --version
```

Para verificar si Node.js está instalado:

```bash
node --version
```

Para verificar si npm está instalado:

```bash
npm --version
```

---

# Cómo correr el proyecto para probar su funcionamiento

Para probar el funcionamiento del proyecto se deben ejecutar dos partes:

1. **Backend:** procesa las preguntas del usuario y consulta la base de conocimiento.
2. **Frontend:** muestra la página web y el chat donde el usuario interactúa con el agente.

Es importante mantener abiertas las dos terminales mientras se prueba el sistema.

---

## 1. Abrir el proyecto en Visual Studio Code

Primero abre la carpeta principal del proyecto en Visual Studio Code.

La estructura principal debe verse similar a esta:

```bash
AGENTE-DE-SOPORTE/
│
├── backend/
├── frontend/
└── README.md
```

---

## 2. Configurar el backend

Abre una terminal en Visual Studio Code y entra a la carpeta del backend:

```bash
cd backend
```

Crea el entorno virtual:

```bash
python -m venv venv
```

Activa el entorno virtual en Windows:

```bash
.\venv\Scripts\activate
```

Instala las dependencias necesarias:

```bash
pip install -r requirements.txt
```

Si falta alguna dependencia, puedes instalar las principales manualmente:

```bash
pip install fastapi uvicorn python-dotenv langchain langchain-openai faiss-cpu pypdf numpy
```

---

## 3. Configurar el archivo `.env`

Dentro de la carpeta `backend`, debe existir un archivo llamado `.env`.

Ejemplo de configuración:

```env
OPENAI_API_KEY=TU_API_KEY_AQUI
```

Reemplaza `TU_API_KEY_AQUI` por tu clave real de OpenAI.

> Importante: no compartas tu API Key y no subas el archivo `.env` a GitHub.

---

## 4. Ejecutar el backend

Dentro de la carpeta `backend`, ejecuta:

```bash
uvicorn main:app --reload
```

Si todo está correcto, debe aparecer un mensaje similar a este:

```bash
Uvicorn running on http://127.0.0.1:8000
```

Esto significa que el backend ya está funcionando.

Para comprobarlo, abre en el navegador:

```bash
http://127.0.0.1:8000
```

También puedes entrar a la documentación automática de la API:

```bash
http://127.0.0.1:8000/docs
```

Desde esa página puedes revisar y probar los endpoints disponibles del backend.

---

## 5. Configurar el frontend

Ahora abre otra terminal en Visual Studio Code.

Desde la carpeta principal del proyecto, entra a la carpeta del frontend:

```bash
cd frontend
```

Instala las dependencias del frontend:

```bash
npm install
```

Este comando solo es necesario la primera vez o cuando se descargue el proyecto en otra computadora.

---

## 6. Ejecutar el frontend

Dentro de la carpeta `frontend`, ejecuta:

```bash
npm run dev
```

Si todo está correcto, aparecerá una dirección similar a esta:

```bash
http://localhost:5173
```

Abre esa dirección en el navegador.

Ahí se mostrará la página web del proyecto con el chat del agente de soporte.

---

## 7. Probar el funcionamiento del agente

Con el backend y el frontend ejecutándose al mismo tiempo, abre el navegador en:

```bash
http://localhost:5173
```

Luego escribe una pregunta en el chat, por ejemplo:

```text
¿Cuáles son los horarios de atención?
```

```text
¿Qué trámites puedo realizar?
```

```text
¿Qué dice el reglamento?
```

```text
¿Cuáles son las preguntas frecuentes?
```

El sistema enviará la pregunta al backend, el agente buscará información en los archivos de la carpeta `knowledge_base` y devolverá una respuesta al usuario.

---

## Comandos resumidos para correr el proyecto

### Terminal 1: backend

```bash
cd backend
.\venv\Scripts\activate
uvicorn main:app --reload
```

### Terminal 2: frontend

```bash
cd frontend
npm install
npm run dev
```

Luego abre en el navegador:

```bash
http://localhost:5173
```

---

## Resultado esperado

Al ejecutar correctamente el proyecto, el usuario podrá:

1. Entrar a la página web.
2. Escribir una pregunta en el chat.
3. Enviar la consulta al agente.
4. Recibir una respuesta basada en los documentos internos.
5. Probar el funcionamiento del agente de soporte con RAG.

---

## Flujo de funcionamiento

El flujo general del sistema es el siguiente:

1. El usuario abre la página web.
2. El usuario escribe una pregunta en el chat.
3. El frontend envía la pregunta al backend.
4. El backend recibe la pregunta mediante FastAPI.
5. El archivo `rag_agent.py` procesa la consulta.
6. El agente busca información en los archivos de `knowledge_base`.
7. Se genera una respuesta usando inteligencia artificial.
8. El backend devuelve la respuesta al frontend.
9. El usuario visualiza la respuesta en el chat.

---

## Archivos que no deben subirse a GitHub

Antes de subir el proyecto a GitHub, asegúrate de no subir archivos sensibles o innecesarios.

No subir:

```bash
backend/.env
backend/venv/
frontend/node_modules/
backend/__pycache__/
```

---

## `.gitignore` recomendado para el backend

Dentro de `backend/.gitignore` se recomienda tener:

```gitignore
venv/
__pycache__/
*.pyc
.env
```

---

## `.gitignore` recomendado para el frontend

Dentro de `frontend/.gitignore` se recomienda tener:

```gitignore
node_modules/
dist/
.env
```

---

## Comandos para subir el proyecto a GitHub

Desde la carpeta principal del proyecto:

```bash
git init
```

Agrega los archivos:

```bash
git add .
```

Crea el primer commit:

```bash
git commit -m "Primer commit del proyecto Agente de Soporte"
```

Conecta el repositorio remoto:

```bash
git remote add origin URL_DEL_REPOSITORIO
```

Ejemplo:

```bash
git remote add origin https://github.com/usuario/Agente-de-Soporte.git
```

Cambia la rama principal a `main`:

```bash
git branch -M main
```

Sube el proyecto:

```bash
git push -u origin main
```

---

## Posibles errores y soluciones

### Error: `ModuleNotFoundError`

Este error aparece cuando falta instalar una librería de Python.

Solución:

```bash
pip install -r requirements.txt
```

---

### Error: `OPENAI_API_KEY not found`

Este error aparece cuando no se configuró correctamente la API Key.

Solución:

1. Verifica que el archivo `.env` esté dentro de la carpeta `backend`.
2. Verifica que tenga esta línea:

```env
OPENAI_API_KEY=TU_API_KEY_AQUI
```

3. Reinicia el backend.

---

### Error: el frontend no conecta con el backend

Verifica que el backend esté corriendo en:

```bash
http://127.0.0.1:8000
```

También revisa que en el frontend esté configurada correctamente la URL del backend.

---

### Error: `npm` no se reconoce

Este error aparece cuando Node.js no está instalado correctamente.

Solución:

1. Instala Node.js.
2. Cierra y abre nuevamente la terminal.
3. Ejecuta:

```bash
node --version
npm --version
```

---

## Autor

Proyecto desarrollado como práctica académica para implementar un agente de soporte inteligente utilizando RAG, FastAPI, React y tecnologías de inteligencia artificial.

---

## Conclusión

Este proyecto demuestra cómo se puede integrar un agente inteligente dentro de una aplicación web.  
El uso de RAG permite que las respuestas no dependan únicamente del modelo de inteligencia artificial, sino también de documentos internos que contienen información específica del proyecto.

Gracias a la separación entre backend y frontend, el sistema es más ordenado, fácil de mantener y escalable para futuras mejoras.