from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy import Column, Integer, String, ForeignKey
from db_depends import Base


class Book(Base):
    __tablename__ = 'books'
    id :int  = Column(Integer, primary_key=True, autoincrement=True)
    name: str = Column(String(50), nullable=False)
    pages :int = Column(Integer, nullable=False)
    author_id :int = Column(Integer,ForeignKey('authors.id'),nullable=False)
    author = relationship('Author', back_populates='books')

