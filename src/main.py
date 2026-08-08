from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from src.models.user import User
from src.database.base import Base
from src.database.connection import engine
from src.api.routes.student_routes import router as student_router
from src.api.routes.user_routes import router as user_router
from src.api.routes.auth_routes import router as auth_router
from src.exceptions.student_exceptions import (
    StudentAlreadyExistsException,
    StudentNotFoundException,
    InvalidGPAException,
)
from src.handlers.exception_handlers import register_exception_handlers

def test_database_connection() -> None:
    """
    Test the connection to the MySQL database.
    """
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT VERSION();"))
            version = result.fetchone()

            print("=" * 50)
            print("✅ Database Connected Successfully!")
            print(f"MySQL Version: {version[0]}")
            print("=" * 50)

    except Exception as error:
        print("=" * 50)
        print("❌ Database Connection Failed!")
        print(error)
        print("=" * 50)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Runs once when the application starts and once when it shuts down.
    """

    print("\n🚀 Starting Student Management System API...\n")

    # Test database connection
    test_database_connection()

    # Create database tables if they do not exist
    Base.metadata.create_all(bind=engine)

    print("✅ Database tables are ready.\n")

    # Application starts here
    yield

    # Application shuts down here
    print("\n🛑 Shutting down Student Management System API...\n")


app = FastAPI(
    title="Student Management System API",
    description="Backend API for managing students.",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)

# Register all API routes
app.include_router(student_router)
app.include_router(user_router)
app.include_router(auth_router)


@app.get("/", tags=["Home"])
def root():
    """
    Root endpoint.
    """
    return {
        "message": "Welcome to the Student Management System API!"
    }