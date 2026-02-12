import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()

# The URL should look like: postgresql://postgres:password@localhost:5432/talent_gpt
DATABASE_URL = os.getenv("DATABASE_URL")

# Engine is the actual connection point
engine = create_engine(DATABASE_URL)

# SessionLocal is what we use to actually talk to the DB in our routes
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

# Dependency used in FastAPI routes to get a DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()