from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer
from config import SECRET_KEY, ALGORITHM
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException, status
from depends import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from models import User

ACCESS_TOKEN_EXPIRED_MINUTES = 30
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/token")


pwd_context = CryptContext(schemes=["bcrypt"])

def hash_password(password:str):
    return pwd_context.hash(password)


def is_correct_password(input_password : str, saved_password)->bool:
    return pwd_context.verify(input_password, saved_password)

def create_access_token(data:dict):
    payload = data.copy()
    exp = {"exp":datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRED_MINUTES)}
    payload.update(exp)
    return jwt.encode(payload,SECRET_KEY,ALGORITHM)


def get_current_user(token:str = Depends(oauth2_scheme), db:Session = Depends(get_db)):

    credention_exeption = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="UNAuthorized")
    try:
        decode_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email : str = decode_token["username"]
        if email is None:
            raise credention_exeption
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has been expired!")
    except jwt.PyJWTError:
        raise credention_exeption
    
    get_user_query = select(User).where(User.name == email)
    user_db = db.execute(get_user_query).scalars().first()
    if user_db is None:
        raise credention_exeption
    return user_db


