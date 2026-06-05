import { useState } from "react";
import axios from "axios";

function Login({ setLoggedIn, setPage }) {

  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const login = async () => {

    try {

      const response = await axios.post(
        "http://127.0.0.1:8000/auth/login",
        {
          email,
          password
        }
      );

      localStorage.setItem(
        "token",
        response.data.access_token
      );

      setLoggedIn(true);

    } catch {

      alert("Credenciales inválidas");
    }
  };

  return (

    <div className="auth-container">

      <div className="auth-card">

        <h1>🍳 Smart Recipes AI</h1>

        <h2>Iniciar Sesión</h2>

        <input
          type="email"
          placeholder="Correo electrónico"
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
          onClick={login}
        >
          Entrar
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

export default Login;