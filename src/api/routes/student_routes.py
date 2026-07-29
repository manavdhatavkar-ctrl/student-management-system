from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from src.api.dependencies import get_student_service
from src.schemas.student_schema import StudentCreate, StudentResponse
from src.services.student_service import StudentService

router = APIRouter(
    prefix="/students",
    tags=["Students"],
)


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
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

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )

@router.get(
    "/{student_id}",
    response_model=StudentResponse
)
def get_student(
    student_id: int,
    service: StudentService = Depends(get_student_service),
):
    """
    Retrieve a student by ID.
    """
    try:
        return service.get_student_by_id(student_id)

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

@router.get(
    "",
    response_model=list[StudentResponse],
)
def get_all_students(
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    """
    Retrieve all students.
    """

    return service.get_all_students()

@router.put(
    "/{student_id}",
    response_model=StudentResponse,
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

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )

@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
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
    """

    try:
        service.delete_student(student_id)

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        )