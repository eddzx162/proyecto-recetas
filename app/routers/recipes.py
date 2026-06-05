from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import json

from app.database import get_db
from app.models.recipe import Recipe
from app.models.ingredient import Ingredient
from app.schemas.recipe import RecipeCreate
from app.services.llm_service import generate_recipe
from app.schemas.rating import RatingRequest

router = APIRouter(
    prefix="/recipes",
    tags=["Recipes"]
)


@router.post("/")
def create_recipe(
    recipe: RecipeCreate,
    db: Session = Depends(get_db)
):

    new_recipe = Recipe(
        title=recipe.title,
        content=recipe.content,
        user_id=1
    )

    db.add(new_recipe)
    db.commit()

    return {
        "message": "Receta guardada"
    }


@router.get("/")
def get_recipes(
    db: Session = Depends(get_db)
):

    recipes = db.query(Recipe).all()

    return recipes


@router.delete("/{recipe_id}")
def delete_recipe(
    recipe_id: int,
    db: Session = Depends(get_db)
):

    recipe = db.query(Recipe).filter(
        Recipe.id == recipe_id
    ).first()

    if recipe:

        db.delete(recipe)
        db.commit()

        return {
            "message": "Receta eliminada"
        }

    return {
        "message": "Receta no encontrada"
    }


@router.post("/generate")
def generate_recipe_from_inventory(
    db: Session = Depends(get_db)
):

    ingredients = db.query(Ingredient).all()

    ingredient_list = []

    for ingredient in ingredients:

        ingredient_list.append(
            f"{ingredient.name} ({ingredient.quantity})"
        )

    recipe_data = generate_recipe(
        ingredient_list
    )

    if "error" in recipe_data:

        return recipe_data

    recipe = Recipe(
        title=recipe_data["nombre"],
        content=json.dumps(
            recipe_data,
            ensure_ascii=False
        ),
        user_id=1
    )

    db.add(recipe)
    db.commit()

    return recipe_data


@router.get("/generated")
def get_generated_recipes(
    db: Session = Depends(get_db)
):

    recipes = db.query(Recipe).all()

    result = []

    for recipe in recipes:

        try:

            content = json.loads(
                recipe.content
            )

        except:

            content = recipe.content

        result.append({
            "id": recipe.id,
            "title": recipe.title,
            "content": content,
            "user_id": recipe.user_id
        })

    return result
@router.put("/{recipe_id}/rate")
def rate_recipe(
    recipe_id: int,
    data: RatingRequest,
    db: Session = Depends(get_db)
):

    recipe = db.query(Recipe).filter(
        Recipe.id == recipe_id
    ).first()

    if not recipe:
        return {
            "message": "Receta no encontrada"
        }

    if data.rating < 1 or data.rating > 5:
        return {
            "message": "La calificación debe estar entre 1 y 5"
        }

    recipe.rating = data.rating

    db.commit()

    return {
        "message": "Calificación guardada",
        "rating": recipe.rating
    }