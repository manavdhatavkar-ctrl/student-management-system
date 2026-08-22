from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.exceptions.student_exceptions import (
    InvalidGPAException,
    StudentAlreadyExistsException,
    StudentNotFoundException,
)

from src.exceptions.user_exceptions import (
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    UsernameAlreadyExistsException,
)


def register_exception_handlers(
    app: FastAPI,
) -> None:
    """
    Register all global exception handlers.
    """

    @app.exception_handler(StudentNotFoundException)
    async def student_not_found_handler(
        request: Request,
        exc: StudentNotFoundException,
    ):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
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
            status_code=status.HTTP_409_CONFLICT,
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
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "detail": str(exc),
            },
        )

    @app.exception_handler(
        UsernameAlreadyExistsException
    )
    async def username_already_exists_handler(
        request: Request,
        exc: UsernameAlreadyExistsException,
    ):
        return JSONResponse(
            status_code=status.HTTP_409_CONFLICT,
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
            status_code=status.HTTP_409_CONFLICT,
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
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={
                "detail": str(exc),
            },
        )