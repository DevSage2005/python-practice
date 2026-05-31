from pydantic import BaseModel, Field
from models.user import Role

class UserSchema(BaseModel):
    name : str = Field(..., min_length=3, max_length=20, description="ВВЕДИТЕ ВАШЕ ИМЯ:")
    surname : str = Field(..., min_length=3, max_length=20, description="ВВЕДИТЕ ВАШУ ФАМИЛИЮ:")
    password : str = Field(...,min_length=5, nullable=False)
    role :Role = Field(default=Role.USER)