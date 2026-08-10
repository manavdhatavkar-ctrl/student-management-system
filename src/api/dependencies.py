from collections.abc import Generator
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from src.core.jwt import decode_access_token
from src.database.connection import SessionLocal
from src.models.user import User

from src.repositories.student_repository import StudentRepository
from src.services.student_service import StudentService

from src.repositories.user_repository import UserRepository
from src.services.user_service import UserService


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_db() -> Generator[Session, None, None]:
    """
    Create a database session for each request.
    """
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def get_student_repository(
    db: Annotated[Session, Depends(get_db)],
) -> StudentRepository:
    """
    Create a StudentRepository.
    """
    return StudentRepository(db)


def get_student_service(
    repository: Annotated[
        StudentRepository,
        Depends(get_student_repository),
    ],
) -> StudentService:
    """
    Create a StudentService.
    """
    return StudentService(repository)


def get_user_repository(
    db: Annotated[Session, Depends(get_db)],
) -> UserRepository:
    """
    Create a UserRepository.
    """
    return UserRepository(db)


def get_user_service(
    repository: Annotated[
        UserRepository,
        Depends(get_user_repository),
    ],
) -> UserService:
    """
    Create a UserService.
    """
    return UserService(repository)


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[Session, Depends(get_db)],
) -> User:
    """
    Get the currently authenticated user from the JWT token.
    """

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials.",
        headers={
            "WWW-Authenticate": "Bearer"
        },
    )

    try:
        # Decode and verify JWT
        payload = decode_access_token(token)

        # Get user ID from JWT
        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        user_id = int(user_id)

    except Exception:
        raise credentials_exception

    # Find user in database
    repository = UserRepository(db)

    user = repository.get_by_id(user_id)

    if user is None:
        raise credentials_exception

    return user


def require_admin(
    current_user: Annotated[
        User,
        Depends(get_current_user),
    ],
) -> User:
    """
    Require the currently authenticated user to be an admin.
    """

    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required.",
        )

    return current_user