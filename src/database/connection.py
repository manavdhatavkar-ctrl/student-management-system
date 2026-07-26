from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.config.settings import (
    DB_HOST,
    DB_PORT,
    DB_USER,
    DB_PASSWORD,
    DB_NAME
)

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(
    DATABASE_URL,
    echo=True,        # Print SQL queries in terminal
    pool_pre_ping=True
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def get_db():
    """
    Provides a database session.
    Automatically closes the session after use.
    """
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()