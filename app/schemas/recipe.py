from pydantic import BaseModel

class RecipeCreate(BaseModel):
    title: str
    content: str

class RecipeResponse(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True