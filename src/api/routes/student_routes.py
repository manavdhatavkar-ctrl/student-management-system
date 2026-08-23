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
    summary="Create student",
    description=(
        "Create a new student record. "
        "Admin access is required."
    ),
    responses={
        201: {
            "description": "Student created successfully."
        },
        401: {
            "description": "Authentication required."
        },
        403: {
            "description": "Admin access required."
        },
        409: {
            "description": "Student email already exists."
        },
        422: {
            "description": "Invalid student data."
        },
    },
)
def create_student(
    student: StudentCreate,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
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
    summary="Search students by name",
    description=(
        "Search student records using the student's first name."
    ),
    responses={
        200: {
            "description": "Matching students returned."
        },
        401: {
            "description": "Authentication required."
        },
    },
)
def search_students(
    name: str,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    return service.search_students_by_name(name)


@router.get(
    "/count",
    summary="Count students",
    description="Return the total number of student records.",
    responses={
        200: {
            "description": "Student count returned."
        },
        401: {
            "description": "Authentication required."
        },
    },
)
def count_students(
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    return {
        "total_students": service.count_students(),
    }


@router.get(
    "/{student_id}/exists",
    summary="Check student existence",
    description=(
        "Check whether a student record exists for the given ID."
    ),
    responses={
        200: {
            "description": "Existence result returned."
        },
        401: {
            "description": "Authentication required."
        },
    },
)
def student_exists(
    student_id: int,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    return {
        "student_id": student_id,
        "exists": service.student_exists(student_id),
    }


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Get student by ID",
    description=(
        "Return a single student record using its unique ID."
    ),
    responses={
        200: {
            "description": "Student returned successfully."
        },
        401: {
            "description": "Authentication required."
        },
        404: {
            "description": "Student not found."
        },
    },
)
def get_student(
    student_id: int,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    return service.get_student_by_id(student_id)


@router.get(
    "",
    response_model=list[StudentResponse],
    summary="List students",
    description=(
        "Return student records with optional filtering, "
        "sorting, and pagination."
    ),
    responses={
        200: {
            "description": "Student list returned successfully."
        },
        400: {
            "description": (
                "Invalid GPA, pagination, or sorting parameters."
            )
        },
        401: {
            "description": "Authentication required."
        },
    },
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
    summary="Update student",
    description=(
        "Update an existing student record. "
        "Admin access is required."
    ),
    responses={
        200: {
            "description": "Student updated successfully."
        },
        401: {
            "description": "Authentication required."
        },
        403: {
            "description": "Admin access required."
        },
        404: {
            "description": "Student not found."
        },
        409: {
            "description": "Student email already exists."
        },
        422: {
            "description": "Invalid student data."
        },
    },
)
def update_student(
    student_id: int,
    student: StudentCreate,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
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
    summary="Delete student",
    description=(
        "Delete a student record. "
        "Admin access is required."
    ),
    responses={
        204: {
            "description": "Student deleted successfully."
        },
        401: {
            "description": "Authentication required."
        },
        403: {
            "description": "Admin access required."
        },
        404: {
            "description": "Student not found."
        },
    },
)
def delete_student(
    student_id: int,
    service: Annotated[
        StudentService,
        Depends(get_student_service),
    ],
):
    service.delete_student(student_id)