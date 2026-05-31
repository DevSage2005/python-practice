from fastapi import FastAPI, Path, status, HTTPException, Body, Depends
from routers import books_router
from routers import authors_router


app = FastAPI()

app.include_router(books_router.router)
app.include_router(authors_router.author_router)