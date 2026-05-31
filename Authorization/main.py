from sqlalchemy.schema import CreateTable
from models.user import User
from fastapi import FastAPI
from routers.user_router import router as user_rout
from routers.book_router import router as book_rout

app = FastAPI()

app.include_router(user_rout)
app.include_router(book_rout)