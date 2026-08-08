from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from src.api.dependencies import (
    get_current_user,
    get_user_service,
)
from src.models.user import User
from src.schemas.user_schema import (
    UserCreate,
    UserResponse,
)
from src.services.user_service import UserService


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register_user(
    user: UserCreate,
    service: Annotated[
        UserService,
        Depends(get_user_service),
    ],
):
    """
    Register a new user.
    """

    try:
        return service.register_user(
            username=user.username,
            email=user.email,
            password=user.password,
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        )


@router.get(
    "/me",
    response_model=UserResponse,
)
def get_my_profile(
    current_user: Annotated[
        User,
        Depends(get_current_user),
    ],
):
    """
    Retrieve the currently authenticated user's profile.
    """

    return current_user