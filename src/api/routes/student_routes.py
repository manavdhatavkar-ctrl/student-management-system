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

from src.exceptions.student_exceptions import (
    StudentAlreadyExistsException,
    StudentNotFoundException,
    InvalidGPAException,
)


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

    try:
        return service.create_student(
            first_name=student.first_name,
            last_name=student.last_name,
            email=student.email,
            course=student.course,
            enrollment_year=student.enrollment_year,
            gpa=student.gpa,
        )

    except StudentAlreadyExistsException as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        )

    except InvalidGPAException as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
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
        "total_students": service.count_students()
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

    try:
        return service.get_student_by_id(
            student_id
        )

    except StudentNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )


@router.get(
    "",
    response_model=list[StudentResponse],
)
def get_students(
    course: str | None = None,
    year: int | None = None,
    minimum_gpa: float | None = None,
    limit: int | None = None,
    offset: int = 0,
    sort_by: str | None = None,
    order: str = "asc",
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ] = None,
):
    """
    Retrieve students.

    - If course is provided, return students from that course.
    - If year is provided, return students from that enrollment year.
    - If minimum_gpa is provided, return students whose GPA is
      greater than or equal to it.
    - If sort_by is provided, return sorted students.
    - If limit is provided, return paginated students.
    - Otherwise, return all students.
    """

    try:
        # Filter by course
        if course:
            return service.get_students_by_course(
                course
            )

        # Filter by enrollment year
        if year is not None:
            return service.get_students_by_enrollment_year(
                year
            )

        # Filter by minimum GPA
        if minimum_gpa is not None:
            return service.get_students_by_gpa(
                minimum_gpa
            )

        # Sort students
        if sort_by:
            return service.get_sorted_students(
                sort_by=sort_by,
                order=order,
            )

        # Pagination
        if limit is not None:
            return service.get_paginated_students(
                limit=limit,
                offset=offset,
            )

        # Return all students
        return service.get_all_students()

    except InvalidGPAException as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )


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

    try:
        return service.update_student(
            student_id=student_id,
            first_name=student.first_name,
            last_name=student.last_name,
            email=student.email,
            course=student.course,
            enrollment_year=student.enrollment_year,
            gpa=student.gpa,
        )

    except StudentNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )

    except StudentAlreadyExistsException as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        )

    except InvalidGPAException as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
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

    try:
        service.delete_student(
            student_id
        )

    except StudentNotFoundException as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )