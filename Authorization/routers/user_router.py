from fastapi import APIRouter, Depends, Body, HTTPException, status
from schemas.user_schema import UserSchema
from depends import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from models.user import User
from auth import hash_password,is_correct_password, create_access_token



from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/users", tags=["User Router"])

@router.post("/", response_model=UserSchema, status_code=201)
async def create_user(user: UserSchema, db:Session =  Depends(get_db)):
    user.password = hash_password(user.password)
    result = User(**user.model_dump())
    db.add(result)
    db.commit()
    db.refresh(result)
    return result


@router.post("/token")
async def login(form_data:OAuth2PasswordRequestForm = Depends(), db:Session = Depends(get_db)):
    query = select(User).where(form_data.username==User.name)
    user = db.execute(query).scalars().first()
    if user==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Пользователя с таким именем не найдено!")
    
    if not is_correct_password(form_data.password ,user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Неверный пароль!")
    token = create_access_token(data={"username":user.name, "password":user.password, "role":user.role.value})
    return {"access_token":token, "token_type": "bearer"}

    




