from typing import Optional

from sqlalchemy.orm import Session

from src.models.student import Student


class StudentRepository:
    """
    Handles all database operations related to Student.
    """

    def __init__(self, db: Session):
        self.db = db

    def create(self, student: Student) -> Student:
        """
        Save a new student to the database.
        """
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def get_by_id(self, student_id: int) -> Optional[Student]:
        """
        Retrieve a student by primary key ID.
        """
        return (
            self.db
            .query(Student)
            .filter(Student.id == student_id)
            .first()
        )

    def get_all(self) -> list[Student]:
        """
        Retrieve all students from the database.
        """
        return (
            self.db
            .query(Student)
            .all()
        )

    def get_by_email(self, email: str) -> Optional[Student]:
        """
        Retrieve a student by email.
        """
        return(
            self.db
            .query(Student)
            .filter(Student.email == email)
            .first()
        )

    def count(self) -> int:
        """
        Count the total number of students in the database.
        """
        return (
            self.db
            .query(Student)
            .count()
        )

    def exists(self, student_id: int) -> bool:
        """
        Check if a student exists by ID.
        """
        return (
            self.db
            .query(Student)
            .filter(Student.id == student_id)
            .first()
            is not None
        )

    def update(self, student: Student) -> Student:
        """
        Update an existing student in the database.
        """
        self.db.commit()
        self.db.refresh(student)
        return student

    def delete(self, student: Student) -> None:
        """
        Delete a student from the database.
        """
        self.db.delete(student)
        self.db.commit()