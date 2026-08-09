from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.exceptions.student_exceptions import (
    StudentAlreadyExistsException,
    StudentNotFoundException,
    InvalidGPAException,
)

from src.exceptions.user_exceptions import (
    UsernameAlreadyExistsException,
    EmailAlreadyExistsException,
    InvalidCredentialsException,
)


def register_exception_handlers(app: FastAPI):
    """
    Register all global exception handlers.
    """

    # -----------------------------
    # Student Exceptions
    # -----------------------------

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

    # -----------------------------
    # User Exceptions
    # -----------------------------

    @app.exception_handler(
        UsernameAlreadyExistsException
    )
    async def username_already_exists_handler(
        request: Request,
        exc: UsernameAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=409,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(
        EmailAlreadyExistsException
    )
    async def email_already_exists_handler(
        request: Request,
        exc: EmailAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=409,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(
        InvalidCredentialsException
    )
    async def invalid_credentials_handler(
        request: Request,
        exc: InvalidCredentialsException,
    ):
        return JSONResponse(
            status_code=401,
            content={
                "detail": str(exc),
            },
        )