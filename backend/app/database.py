# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base
from .settings import settings

# Create SQLAlchemy engine
engine = create_engine(settings.DATABASE_URL, echo=True)  # echo=True logs SQL queries

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create tables in the database
def init_db():
    Base.metadata.create_all(bind=engine)
