function Home({ setPage }) {

  return (

    <div className="hero">

      <div className="hero-card">

        <h1>🍳 Smart Recipes AI</h1>

        <p>
          Genera recetas inteligentes
          usando los ingredientes
          que tienes disponibles.
        </p>

        <button
          className="primary-btn"
          onClick={() => setPage("login")}
        >
          Iniciar Sesión
        </button>

        <p>
          ¿No tienes cuenta?
        </p>

        <button
          className="secondary-btn"
          onClick={() => setPage("register")}
        >
          Registrarse
        </button>

      </div>

    </div>

  );
}

export default Home;