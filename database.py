import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

load_dotenv()

url=os.getenv("DATABASE_URL")

engine=create_engine(url)

READONLY_DATABASE_URL=os.getenv("READONLY_DATABASE_URL")
readonly_engine=create_engine(READONLY_DATABASE_URL)

SessionLocal=sessionmaker(bind=engine,
                          autocommit=False,
                          autoflush=False)

class Base(DeclarativeBase):
    pass