from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.exceptions.student_exceptions import (
    StudentAlreadyExistsException,
    StudentNotFoundException,
    InvalidGPAException,
)


def register_exception_handlers(app: FastAPI):
    """
    Register all global exception handlers.
    """

    @app.exception_handler(StudentNotFoundException)
    async def student_not_found_handler(
        request: Request,
        exc: StudentNotFoundException,
    ):
        return JSONResponse(
            status_code=404,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(StudentAlreadyExistsException)
    async def student_already_exists_handler(
        request: Request,
        exc: StudentAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=409,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(InvalidGPAException)
    async def invalid_gpa_handler(
        request: Request,
        exc: InvalidGPAException,
    ):
        return JSONResponse(
            status_code=400,
            content={
                "detail": str(exc),
            },
        )