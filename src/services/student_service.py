from src.core.logger import logger
from src.models.student import Student
from src.repositories.student_repository import StudentRepository

from src.exceptions.student_exceptions import (
    StudentAlreadyExistsException,
    StudentNotFoundException,
    InvalidGPAException,
)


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

        existing_student = self.repository.get_by_email(email)

        if existing_student:
            raise StudentAlreadyExistsException(email)

        if not (0 <= gpa <= 10):
            raise InvalidGPAException(gpa)

        logger.info(
            f"Creating student: {email}"
        )

        student = Student(
            first_name=first_name,
            last_name=last_name,
            email=email,
            course=course,
            enrollment_year=enrollment_year,
            gpa=gpa,
        )

        student = self.repository.create(student)

        logger.info(
            f"Student created successfully with ID {student.id}"
        )

        return student

    def get_student_by_id(
        self,
        student_id: int,
    ) -> Student:
        """
        Retrieve a student by ID.
        """

        student = self.repository.get_by_id(
            student_id
        )

        if student is None:
            raise StudentNotFoundException(
                student_id
            )

        return student

    def get_all_students(
        self,
    ) -> list[Student]:
        """
        Retrieve all students.
        """

        return self.repository.get_all()

    def get_paginated_students(
        self,
        limit: int,
        offset: int,
    ) -> list[Student]:
        """
        Retrieve students using pagination.
        """

        if limit < 1:
            raise ValueError(
                "Limit must be at least 1."
            )

        if limit > 100:
            raise ValueError(
                "Limit cannot exceed 100."
            )

        if offset < 0:
            raise ValueError(
                "Offset cannot be negative."
            )

        return self.repository.get_paginated(
            limit=limit,
            offset=offset,
        )

    def get_sorted_students(
        self,
        sort_by: str,
        order: str,
    ) -> list[Student]:
        """
        Retrieve students sorted by a given field.
        """

        allowed_fields = [
            "first_name",
            "last_name",
            "email",
            "course",
            "enrollment_year",
            "gpa",
        ]

        if sort_by not in allowed_fields:
            raise ValueError(
                f"Cannot sort by '{sort_by}'."
            )

        if order.lower() not in [
            "asc",
            "desc",
        ]:
            raise ValueError(
                "Order must be either 'asc' or 'desc'."
            )

        return self.repository.get_sorted(
            sort_by=sort_by,
            order=order,
        )

    def count_students(
        self,
    ) -> int:
        """
        Return the total number of students.
        """

        return self.repository.count()

    def student_exists(
        self,
        student_id: int,
    ) -> bool:
        """
        Check whether a student exists.
        """

        return self.repository.exists(
            student_id
        )

    def get_students_by_course(
        self,
        course: str,
    ) -> list[Student]:
        """
        Retrieve all students belonging to a specific course.
        """

        return self.repository.get_by_course(
            course
        )

    def get_students_by_enrollment_year(
        self,
        year: int,
    ) -> list[Student]:
        """
        Retrieve students by enrollment year.
        """

        return self.repository.get_by_enrollment_year(
            year
        )

    def get_students_by_gpa(
        self,
        minimum_gpa: float,
    ) -> list[Student]:
        """
        Retrieve students whose GPA is greater than
        or equal to the given value.
        """

        if not (0 <= minimum_gpa <= 10):
            raise InvalidGPAException(
                minimum_gpa
            )

        return self.repository.get_by_gpa(
            minimum_gpa
        )

    def search_students_by_name(
        self,
        name: str,
    ) -> list[Student]:
        """
        Search students by first name.
        """

        return self.repository.search_by_name(
            name
        )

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

        student = self.get_student_by_id(
            student_id
        )

        existing_student = (
            self.repository.get_by_email(
                email
            )
        )

        if (
            existing_student
            and existing_student.id != student_id
        ):
            raise StudentAlreadyExistsException(
                email
            )

        if not (0 <= gpa <= 10):
            raise InvalidGPAException(
                gpa
            )

        student.first_name = first_name
        student.last_name = last_name
        student.email = email
        student.course = course
        student.enrollment_year = enrollment_year
        student.gpa = gpa

        return self.repository.update(
            student
        )

    def delete_student(
        self,
        student_id: int,
    ) -> None:
        """
        Delete a student by ID.
        """

        student = self.get_student_by_id(
            student_id
        )

        self.repository.delete(
            student
        )