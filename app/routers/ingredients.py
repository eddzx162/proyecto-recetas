from fastapi import APIRouter

from app.database import SessionLocal
from app.models.ingredient import Ingredient
from app.schemas.ingredient import IngredientCreate

router = APIRouter(
    prefix="/ingredients",
    tags=["Ingredients"]
)

@router.post("/")
def create_ingredient(ingredient: IngredientCreate):

    db = SessionLocal()

    new_ingredient = Ingredient(
        name=ingredient.name,
        quantity=ingredient.quantity,
        user_id=1
    )

    db.add(new_ingredient)
    db.commit()

    return {
        "message": "Ingrediente creado"
    }

@router.get("/")
def get_ingredients():

    db = SessionLocal()

    ingredients = db.query(Ingredient).all()

    return ingredients

@router.delete("/{ingredient_id}")
def delete_ingredient(ingredient_id: int):

    db = SessionLocal()

    ingredient = db.query(Ingredient).filter(
        Ingredient.id == ingredient_id
    ).first()

    if ingredient:

        db.delete(ingredient)

        db.commit()

        return {
            "message": "Ingrediente eliminado"
        }

    return {
        "message": "Ingrediente no encontrado"
    }