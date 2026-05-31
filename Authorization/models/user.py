from database import Base
from sqlalchemy import Column, String, Integer, Enum as SqlEnum
from enum import Enum


class Role(Enum):
    ADMIN = "ADMIN", 
    USER = "USER"



class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=False, nullable=False)
    surname = Column(String(100), unique=True, nullable=False)
    password = Column(String(100), nullable=False)
    role = Column(SqlEnum(Role))





