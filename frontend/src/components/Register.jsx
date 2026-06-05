import { useState } from "react";
import axios from "axios";

function Register({ setPage }) {

  const [username, setUsername] = useState("");

  const [email, setEmail] = useState("");

  const [password, setPassword] = useState("");

  const register = async () => {

    try {

      await axios.post(
        "http://127.0.0.1:8000/auth/register",
        {
          username,
          email,
          password
        }
      );

      alert("Usuario registrado");

      setPage("login");

    } catch {

      alert("Error al registrar");
    }
  };

  return (

    <div className="auth-container">

      <div className="auth-card">

        <h1>🍳 Smart Recipes AI</h1>

        <h2>Crear Cuenta</h2>

        <input
          placeholder="Usuario"
          value={username}
          onChange={(e) =>
            setUsername(e.target.value)
          }
        />

        <input
          placeholder="Email"
          value={email}
          onChange={(e) =>
            setEmail(e.target.value)
          }
        />

        <input
          type="password"
          placeholder="Contraseña"
          value={password}
          onChange={(e) =>
            setPassword(e.target.value)
          }
        />

        <button
          className="primary-btn"
          onClick={register}
        >
          Registrarme
        </button>

        <button
          className="link-btn"
          onClick={() => setPage("home")}
        >
          ← Volver
        </button>

      </div>

    </div>

  );
}

export default Register;