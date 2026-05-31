from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db_depends import get_db
from models.book import Book as BookBase
from schemas import Book as BookSchema

from schemas import Book, BookUpdate

router = APIRouter(prefix="/books", tags=["books"])


@router.post("/book", response_model=BookSchema, status_code=201)
async def create_book(book: BookUpdate, db: AsyncSession = Depends(get_db)):
    newBook = BookBase(**book.model_dump())
    db.add(newBook)
    await db.commit()
    return newBook

