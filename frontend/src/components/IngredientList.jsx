import { useEffect, useState } from "react";
import axios from "axios";

function IngredientList() {

  const [ingredients, setIngredients] = useState([]);

  const loadIngredients = async () => {

    const response = await axios.get(
      "http://127.0.0.1:8000/ingredients/"
    );

    setIngredients(response.data);
  };

  const deleteIngredient = async (id) => {

    await axios.delete(
      `http://127.0.0.1:8000/ingredients/${id}`
    );

    loadIngredients();
  };

  useEffect(() => {
    loadIngredients();
  }, []);

  return (
    <div>

      <h2>Ingredientes actuales</h2>

      {
        ingredients.map(ingredient => (

          <div
            key={ingredient.id}
            style={{
              display: "flex",
              justifyContent: "space-between",
              marginBottom: "10px",
              border: "1px solid gray",
              padding: "10px",
              borderRadius: "8px"
            }}
          >

            <div>
              <strong>{ingredient.name}</strong>
              {" - "}
              {ingredient.quantity}
            </div>

            <button
              onClick={() =>
                deleteIngredient(
                  ingredient.id
                )
              }
            >
              Eliminar
            </button>

          </div>

        ))
      }

    </div>
  );
}

export default IngredientList;