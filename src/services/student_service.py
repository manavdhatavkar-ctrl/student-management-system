from typing import Optional

from src.models.student import Student
from src.repositories.student_repository import StudentRepository


class StudentService:
    """
    Handles business logic related to students.
    """

    def __init__(self, repository: StudentRepository):
        self.repository = repository

    def create_student(
        self,
        first_name: str,
        last_name: str,
        email: str,
        course: str,
        enrollment_year: int,
        gpa: float,
    ) -> Student:
        """
        Create a new student after validating business rules.
        """

        # Check if email already exists
        existing_student = self.repository.get_by_email(email)

        if existing_student:
            raise ValueError("Student with this email already exists.")

        # Validate GPA
        if not (0 <= gpa <= 10):
            raise ValueError("GPA must be between 0 and 10.")

        # Create Student object
        student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email,
            course=course,
            enrollment_year=enrollment_year,
            gpa=gpa,
        )

        # Save to database
        return self.repository.create(student)

    def get_student_by_id(self, student_id: int) -> Student:
        """
        Retrieve a student by ID.
        """

        student = self.repository.get_by_id(student_id)

        if student is None:
            raise ValueError(f"Student with ID {student_id} does not exist.")

        return student

    def get_all_students(self) -> list[Student]:
        """
        Retrieve all students.
        """

        return self.repository.get_all()

    def update_student(
        self,
        student_id: int,
        first_name: str,
        last_name: str,
        email: str,
        course: str,
        enrollment_year: int,
        gpa: float,
    ) -> Student:
        """
        Update an existing student's information.
        """

        # Check if student exists
        student = self.get_student_by_id(student_id)

        # Check if another student already uses this email
        existing_student = self.repository.get_by_email(email)

        if existing_student and existing_student.id != student_id:
            raise ValueError("Student with this email already exists.")

        # Validate GPA
        if not (0 <= gpa <= 10):
            raise ValueError("GPA must be between 0 and 10.")

        # Update fields
        student.first_name = first_name
        student.last_name = last_name
        student.email = email
        student.course = course
        student.enrollment_year = enrollment_year
        student.gpa = gpa

        return self.repository.update(student)

    def delete_student(self, student_id: int) -> None:
        """
        Delete a student by ID.
        """

        # Check if student exists
        student = self.get_student_by_id(student_id)

        # Delete the student
        self.repository.delete(student)