import { useState } from "react";

import Home from "./components/Home";
import Login from "./components/Login";
import Register from "./components/Register";
import Dashboard from "./components/Dashboard";

import "./App.css";

function App() {

  const [page, setPage] = useState("home");

  const [loggedIn, setLoggedIn] = useState(
    !!localStorage.getItem("token")
  );

  if (loggedIn) {
    return (
      <Dashboard
        setLoggedIn={setLoggedIn}
      />
    );
  }

  if (page === "login") {
    return (
      <Login
        setPage={setPage}
        setLoggedIn={setLoggedIn}
      />
    );
  }

  if (page === "register") {
    return (
      <Register
        setPage={setPage}
      />
    );
  }

  return (
    <Home
      setPage={setPage}
    />
  );
}

export default App;