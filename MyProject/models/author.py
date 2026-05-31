from db_depends import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String

class Author(Base):
    __tablename__ = 'authors'
    id :int = Column(Integer, primary_key=True, autoincrement=True)
    name: str = Column(String(50), nullable=False)
    age: int = Column(Integer, nullable=False)
    books = relationship('Book', back_populates='author')