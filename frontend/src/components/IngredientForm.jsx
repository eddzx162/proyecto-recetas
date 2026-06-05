import { useState } from "react";
import axios from "axios";

function IngredientForm() {

  const [name, setName] = useState("");
  const [quantity, setQuantity] = useState("");

  const addIngredient = async () => {

    try {

      await axios.post(
        "http://127.0.0.1:8000/ingredients/",
        {
          name,
          quantity
        }
      );

      alert("Ingrediente agregado");

      setName("");
      setQuantity("");

    } catch {

      alert("Error al agregar ingrediente");
    }
  };

  return (
    <div>

      <h2>Agregar ingrediente</h2>

      <input
        placeholder="Nombre"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />

      <br /><br />

      <input
        placeholder="Cantidad"
        value={quantity}
        onChange={(e) => setQuantity(e.target.value)}
      />

      <br /><br />

      <button onClick={addIngredient}>
        Agregar
      </button>

    </div>
  );
}

export default IngredientForm;