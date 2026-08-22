from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from src.api.routes.auth_routes import router as auth_router
from src.api.routes.student_routes import router as student_router
from src.api.routes.user_routes import router as user_router
from src.database.base import Base
from src.database.connection import engine
from src.handlers.exception_handlers import register_exception_handlers
from src.models.user import User


def test_database_connection() -> None:
    """
    Test the connection to the MySQL database.
    """

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT VERSION();")
            )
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
    Run application startup and shutdown tasks.
    """

    print(
        "\n🚀 Starting Student Management System API...\n"
    )

    test_database_connection()

    Base.metadata.create_all(
        bind=engine
    )

    print(
        "✅ Database tables are ready.\n"
    )

    yield

    print(
        "\n🛑 Shutting down Student Management System API...\n"
    )


app = FastAPI(
    title="Student Management System API",
    summary="Secure REST API for managing students and users.",
    description="""
## Student Management System API

A RESTful backend application built with **FastAPI**, **SQLAlchemy**, and **MySQL**.

### Main Features

- User registration
- JWT-based authentication
- Role-based authorization
- Admin-only student management
- Student search and filtering
- Sorting and pagination
- Input validation
- Centralized exception handling

### Authentication

Most student endpoints require authentication.

Use the **Authorize** button in Swagger UI after logging in through:

`POST /auth/login`

The login form uses the user's **email address** in the `username` field.

### Roles

**User**
- View students
- Search students
- Filter students
- Sort students
- Use pagination

**Admin**
- Includes all user permissions
- Create students
- Update students
- Delete students
""",
    version="1.0.0",
    contact={
        "name": "Student Management System API",
    },
    license_info={
        "name": "Educational / Portfolio Project",
    },
    lifespan=lifespan,
)


register_exception_handlers(app)


app.include_router(auth_router)
app.include_router(user_router)
app.include_router(student_router)


@app.get(
    "/",
    tags=["Home"],
    summary="API Home",
    description=(
        "Check whether the Student Management "
        "System API is running."
    ),
)
def root():
    """
    Return a welcome message for the API.
    """

    return {
        "message": (
            "Welcome to the Student Management System API!"
        )
    }