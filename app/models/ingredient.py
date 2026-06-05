from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.database import Base

class Ingredient(Base):

    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    quantity = Column(String)

    user_id = Column(Integer, ForeignKey("users.id"))