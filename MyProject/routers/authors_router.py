from urllib.request import Request

from fastapi import APIRouter
from fastapi.params import Depends

from models import Author as AuthorBase, Author
from schemas import AuthorSchema, AuthorCreate
from db_depends import get_db
from sqlalchemy.ext.asyncio import AsyncSession

author_router = APIRouter(prefix="/authors", tags=["authors"])

@author_router.post("/", status_code=201, response_model=AuthorSchema)
async def create_author(author: AuthorCreate, db: AsyncSession = Depends(get_db)):
    new_Author = Author(**author.model_dump())
    db.add(new_Author)
    await db.commit()
    await db.refresh(new_Author)
    return new_Author