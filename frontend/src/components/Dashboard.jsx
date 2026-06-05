import IngredientForm from "./IngredientForm";
import IngredientList from "./IngredientList";
import RecipeList from "./RecipeList";
import GenerateRecipe from "./GenerateRecipe";

function Dashboard({ setLoggedIn }) {

  const logout = () => {

    localStorage.removeItem("token");

    setLoggedIn(false);
  };

  return (

    <div>

      <nav className="navbar">

        <h2>🍳 Smart Recipes AI</h2>

        <button
          onClick={logout}
          className="logout-btn"
        >
          Logout
        </button>

      </nav>

      <div className="dashboard">

        <div className="card">
          <IngredientForm />
        </div>

        <div className="card">
          <IngredientList />
        </div>
        <div className="card">
            <GenerateRecipe />
        </div>

        <div className="card">
          <RecipeList />
        </div>

      </div>

    </div>

  );
}

export default Dashboard;