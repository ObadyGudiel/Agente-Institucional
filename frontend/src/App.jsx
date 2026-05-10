import { useState } from "react";
import "./styles.css";

function ChatWidget() {
  const [abierto, setAbierto] = useState(false);
  const [pregunta, setPregunta] = useState("");
  const [mensajes, setMensajes] = useState([
    {
      rol: "agente",
      texto: "Hola, soy el asistente virtual del Instituto por Cooperativa Cantón Copepé. ¿En qué puedo ayudarte?"
    }
  ]);

  const enviarPregunta = async () => {
    if (!pregunta.trim()) return;

    const nuevaPregunta = pregunta;

    setMensajes((prev) => [
      ...prev,
      { rol: "usuario", texto: nuevaPregunta }
    ]);

    setPregunta("");

    try {
      const respuesta = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ pregunta: nuevaPregunta })
      });

      const data = await respuesta.json();

      setMensajes((prev) => [
        ...prev,
        { rol: "agente", texto: data.respuesta }
      ]);
    } catch (error) {
      setMensajes((prev) => [
        ...prev,
        {
          rol: "agente",
          texto: "Error al conectar con el backend. Verifica que FastAPI esté encendido."
        }
      ]);
    }
  };

  return (
    <>
      <button className="chat-button" onClick={() => setAbierto(!abierto)}>
        💬
      </button>

      {abierto && (
        <div className="chat-box">
          <div className="chat-header">
            Asistente Virtual
          </div>

          <div className="chat-messages">
            {mensajes.map((msg, index) => (
              <div
                key={index}
                className={msg.rol === "usuario" ? "msg user" : "msg bot"}
              >
                {msg.texto}
              </div>
            ))}
          </div>

          <div className="chat-input">
            <input
              value={pregunta}
              onChange={(e) => setPregunta(e.target.value)}
              placeholder="Escribe tu pregunta..."
              onKeyDown={(e) => {
                if (e.key === "Enter") enviarPregunta();
              }}
            />
            <button onClick={enviarPregunta}>Enviar</button>
          </div>
        </div>
      )}
    </>
  );
}

function App() {
  return (
    <div>
      <header className="hero">
        <nav className="navbar">
          <h2>Instituto por Cooperativa Cantón Copepé</h2>
          <div>
            <a href="#servicios">Servicios</a>
            <a href="#reglamento">Reglamento</a>
            <a href="#contacto">Contacto</a>
          </div>
        </nav>

        <div className="hero-content">
          <h1>Educación básica al servicio de la comunidad</h1>
          <p>
            Institución educativa simulada bajo modalidad por cooperativa,
            comprometida con la formación académica de jóvenes de la comunidad.
          </p>
          <button>Conocer servicios</button>
        </div>
      </header>

      <main>
        <section id="servicios" className="section">
          <h2>Servicios académicos</h2>

          <div className="cards">
            <div className="card">
              <h3>Inscripción</h3>
              <p>
                Atención para estudiantes de primero, segundo y tercero básico.
              </p>
            </div>

            <div className="card">
              <h3>Constancias</h3>
              <p>
                Emisión de constancias de estudio en secretaría del instituto.
              </p>
            </div>

            <div className="card">
              <h3>Reuniones</h3>
              <p>
                Información sobre reuniones de padres de familia y entrega de notas.
              </p>
            </div>
          </div>
        </section>

        <section id="reglamento" className="section gray">
          <h2>Reglamento institucional</h2>
          <p>
            Los estudiantes deben asistir puntualmente, portar correctamente el
            uniforme, respetar a docentes y compañeros, cuidar el mobiliario y
            cumplir con las normas internas del instituto.
          </p>
        </section>

        <section id="contacto" className="section">
          <h2>Contacto</h2>
          <p>
            Horario de atención administrativa: lunes a viernes de 13:00 a 17:00 horas.
          </p>
          <p>
            Jornada de clases: lunes a viernes de 13:00 a 18:00 horas.
          </p>
          <p>
            Área de atención: Secretaría y Dirección del instituto.
          </p>
        </section>
      </main>

      <ChatWidget />
    </div>
  );
}

export default App;