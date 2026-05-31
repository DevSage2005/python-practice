from fastapi import APIRouter, Depends
from auth import get_current_user
from models import User

router = APIRouter(prefix="/books", tags=["Book router"])

my_books = {"Джек Лондон": "Мартин Иден", "Толстой": "Живой"}

@router.get("/")
def get_books(current_user:User = Depends(get_current_user)):
    return my_books