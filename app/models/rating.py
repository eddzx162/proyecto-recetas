from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from app.database import Base

class Rating(Base):

    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True)

    stars = Column(Integer)

    recipe_id = Column(Integer, ForeignKey("recipes.id"))