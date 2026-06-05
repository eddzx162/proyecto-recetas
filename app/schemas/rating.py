from pydantic import BaseModel

class RatingRequest(BaseModel):
    rating: int