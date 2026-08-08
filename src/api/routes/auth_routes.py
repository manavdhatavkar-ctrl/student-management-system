from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from src.api.dependencies import get_user_service
from src.schemas.user_schema import (
    UserCreate,
    UserResponse,
)
from src.services.user_service import UserService
from src.core.jwt import create_access_token


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post("/login")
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

    try:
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

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(error),
            headers={
                "WWW-Authenticate": "Bearer",
            },
        )