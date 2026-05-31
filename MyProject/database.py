
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncEngine, AsyncSession
import os

load_dotenv()

def generate_url():
    return f"postgresql+asyncpg://{os.getenv('DBUSERNAME')}:{os.getenv('DBPASSWORD')}@{os.getenv('DBHOST')}:{os.getenv('DBPORT')}/{os.getenv('DBNAME')}"

print(generate_url())
DATABASE_URL = generate_url()

engine = create_async_engine(DATABASE_URL, echo=True)
async_session_maker = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)




