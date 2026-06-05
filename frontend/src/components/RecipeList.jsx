import { useEffect, useState } from "react";
import axios from "axios";

function RecipeList() {

  const [recipes, setRecipes] = useState([]);

  useEffect(() => {
    loadRecipes();
  }, []);

  const loadRecipes = async () => {

    const response = await axios.get(
      "http://127.0.0.1:8000/recipes/generated"
    );

    setRecipes(response.data);
  };

  return (

    <div>

      <h2>📖 Historial de Recetas</h2>

      {
        recipes.map(recipe => (

          <div
            key={recipe.id}
            className="recipe-card"
          >

            <h3>
              {recipe.title}
            </h3>

            <pre>
              {JSON.stringify(
                recipe.content,
                null,
                2
              )}
            </pre>

          </div>

        ))
      }

    </div>

  );
}

export default RecipeList;