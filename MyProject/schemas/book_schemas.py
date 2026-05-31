from pydantic import BaseModel, Field
from models.author import Author
from schemas.author_schemas import AuthorSchema


class Book(BaseModel):
    name: str
    pages: int
    author: AuthorSchema

class BookUpdate(BaseModel):
    name: str = Field(..., max_length=50, min_length=3)
    pages: int = Field(..., gt=0)
    author_id : int = Field(..., gt=0)