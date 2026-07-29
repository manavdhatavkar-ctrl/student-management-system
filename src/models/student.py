from sqlalchemy import (
    Integer,
    String,
    Date,
    Enum,
    DECIMAL,
    TIMESTAMP,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from src.database.base import Base


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    first_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    last_name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    course: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    enrollment_year: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    gpa: Mapped[float] = mapped_column(
        DECIMAL(3, 2),
        nullable=False
    )

    created_at = mapped_column(
        TIMESTAMP,
        server_default=func.now()
    )

    updated_at = mapped_column(
        TIMESTAMP,
        server_default=func.now(),
        onupdate=func.now()
    )