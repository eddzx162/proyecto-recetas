import axios from "axios";

function GenerateRecipe() {

  const generateRecipe = async () => {

    await axios.post(
      "http://127.0.0.1:8000/recipes/generate"
    );

    window.location.reload();
  };

  return (

    <button
      className="generate-btn"
      onClick={generateRecipe}
    >
      🤖 Generar Receta con IA
    </button>

  );
}

export default GenerateRecipe;