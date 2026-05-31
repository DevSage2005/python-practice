from database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import HTTPException, Body


async def get_db():
    db : Session = SessionLocal()

    try:
        yield db
    finally:
        db.close()





