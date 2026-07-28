from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from src.database.connection import SessionLocal
from src.repositories.student_repository import StudentRepository
from src.services.student_service import StudentService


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