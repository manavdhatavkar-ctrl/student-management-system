from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from src.api.dependencies import (
    get_current_user,
    get_student_service,
    require_admin,
)
from src.schemas.student_schema import (
    StudentCreate,
    StudentResponse,
)
from src.services.student_service import StudentService


router = APIRouter(
    prefix="/students",
    tags=["Students"],
    dependencies=[
        Depends(get_current_user),
    ],
)


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[
        Depends(require_admin),
    ],
)
def create_student(
    student: StudentCreate,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Create a new student.

    Admin access is required.
    """

    return service.create_student(
        first_name=student.first_name,
        last_name=student.last_name,
        email=student.email,
        course=student.course,
        enrollment_year=student.enrollment_year,
        gpa=student.gpa,
    )


@router.get(
    "/search",
    response_model=list[StudentResponse],
)
def search_students(
    name: str,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Search students by first name.
    """

    return service.search_students_by_name(name)


@router.get("/count")
def count_students(
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Return the total number of students.
    """

    return {
        "total_students": service.count_students(),
    }


@router.get("/{student_id}/exists")
def student_exists(
    student_id: int,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Check whether a student exists.
    """

    return {
        "student_id": student_id,
        "exists": service.student_exists(student_id),
    }


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
)
def get_student(
    student_id: int,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Retrieve a student by ID.
    """

    return service.get_student_by_id(student_id)


@router.get(
    "",
    response_model=list[StudentResponse],
)
def get_students(
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
    course: str | None = None,
    year: int | None = None,
    minimum_gpa: float | None = None,
    limit: int | None = None,
    offset: int = 0,
    sort_by: str | None = None,
    order: str = "asc",
):
    """
    Retrieve students.

    - Filter by course.
    - Filter by enrollment year.
    - Filter by minimum GPA.
    - Sort by an allowed field.
    - Apply pagination.
    - Return all students when no query options are provided.
    """

    try:
        if course:
            return service.get_students_by_course(
                course
            )

        if year is not None:
            return service.get_students_by_enrollment_year(
                year
            )

        if minimum_gpa is not None:
            return service.get_students_by_gpa(
                minimum_gpa
            )

        if sort_by:
            return service.get_sorted_students(
                sort_by=sort_by,
                order=order,
            )

        if limit is not None:
            return service.get_paginated_students(
                limit=limit,
                offset=offset,
            )

        return service.get_all_students()

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error


@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    dependencies=[
        Depends(require_admin),
    ],
)
def update_student(
    student_id: int,
    student: StudentCreate,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Update an existing student.

    Admin access is required.
    """

    return service.update_student(
        student_id=student_id,
        first_name=student.first_name,
        last_name=student.last_name,
        email=student.email,
        course=student.course,
        enrollment_year=student.enrollment_year,
        gpa=student.gpa,
    )


@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[
        Depends(require_admin),
    ],
)
def delete_student(
    student_id: int,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Delete a student by ID.

    Admin access is required.
    """

    service.delete_student(student_id)