from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# dialect+driver://username:password@host:port/database
URL = "mysql+pymysql://root:root@localhost:3306/fast_api"

engine = create_engine(URL, echo=True)

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass







