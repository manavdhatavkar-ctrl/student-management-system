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

    student_id: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False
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

    phone: Mapped[str] = mapped_column(
        String(15),
        unique=True
    )

    gender: Mapped[str] = mapped_column(
        Enum("Male", "Female", "Other")
    )

    dob: Mapped[Date] = mapped_column(
        Date
    )

    department: Mapped[str] = mapped_column(
        String(100)
    )

    semester: Mapped[int] = mapped_column(
        Integer
    )

    cgpa: Mapped[float] = mapped_column(
        DECIMAL(3, 2)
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