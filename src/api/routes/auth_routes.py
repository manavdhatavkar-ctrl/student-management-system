from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from src.api.dependencies import get_user_service
from src.core.jwt import create_access_token
from src.services.user_service import UserService


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/login",
    summary="Login user",
    description=(
        "Authenticate a user using email and password "
        "and return a JWT access token."
    ),
    responses={
        200: {
            "description": "Login successful."
        },
        401: {
            "description": "Invalid email or password."
        },
        422: {
            "description": "Invalid request data."
        },
    },
)
def login_user(
    form_data: Annotated[
        OAuth2PasswordRequestForm,
        Depends(),
    ],
    service: Annotated[
        UserService,
        Depends(get_user_service),
    ],
):
    """
    Authenticate a user and return a JWT access token.
    """

    authenticated_user = service.authenticate_user(
        email=form_data.username,
        password=form_data.password,
    )

    access_token = create_access_token(
        data={
            "sub": str(authenticated_user.id),
            "email": authenticated_user.email,
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }