from typing import Optional
from sqlalchemy import asc, desc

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

    def get_paginated(
        self,
        limit: int,
        offset: int,
    ) -> list[Student]:
        """
        Retrieve students using pagination.
        """

        return (
            self.db
            .query(Student)
            .offset(offset)
            .limit(limit)
            .all()
        )

    def get_sorted(
        self,
        sort_by: str,
        order: str,
    ) -> list[Student]:
        """
        Retrieve students sorted by a given field.
        """

        column = getattr(Student, sort_by)

        if order.lower() == "desc":
            return (
                self.db
                .query(Student)
                .order_by(desc(column))
                .all()
            )

        return (
            self.db
            .query(Student)
            .order_by(asc(column))
            .all()
        )

    def get_by_course(self, course: str) -> list[Student]:
        """
        Retrieve all students in a specific course.
        """

        return (
            self.db
            .query(Student)
            .filter(Student.course == course)
            .all()
        )

    def get_by_enrollment_year(
        self,
        year: int,
    ) -> list[Student]:
        """
        Retrieve students by enrollment year.
        """

        return (
            self.db
            .query(Student)
            .filter(Student.enrollment_year == year)
            .all()
        )

    def search_by_name(self, name: str) -> list[Student]:
        """
        Search students by first name.
        """

        return (
            self.db
            .query(Student)
            .filter(Student.first_name.like(f"%{name}%"))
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

    def get_by_gpa(
        self,
        minimum_gpa: float,
    ) -> list[Student]:
        """
        Retrieve students whose GPA is greater than or equal to the given value.
        """

        return (
            self.db
            .query(Student)
            .filter(Student.gpa >= minimum_gpa)
            .all()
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