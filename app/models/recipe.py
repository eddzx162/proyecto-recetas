from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.database import Base

class Recipe(Base):

    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True)

    title = Column(String)

    content = Column(String)

    rating = Column(Integer, nullable=True)

    user_id = Column(Integer, ForeignKey("users.id"))