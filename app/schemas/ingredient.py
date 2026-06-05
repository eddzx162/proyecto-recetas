from pydantic import BaseModel

class IngredientCreate(BaseModel):
    name: str
    quantity: str