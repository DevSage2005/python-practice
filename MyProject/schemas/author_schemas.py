from fastapi.openapi.models import Schema
from pydantic import BaseModel


class AuthorSchema(BaseModel):
    name: str
    age: int

class AuthorCreate(BaseModel):
    name: str
    age: int