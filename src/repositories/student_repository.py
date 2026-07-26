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