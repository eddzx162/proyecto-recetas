from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base
from app.database import engine

from app.models.user import User
from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.rating import Rating

from app.routers.auth import router as auth_router
from app.routers.ingredients import router as ingredient_router
from app.routers.recipes import router as recipe_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Recipe Generator API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(ingredient_router)
app.include_router(recipe_router)

@app.get("/")
def home():
    return {
        "message": "API funcionando"
    }