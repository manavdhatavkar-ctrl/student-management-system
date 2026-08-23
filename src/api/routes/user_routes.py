from typing import Annotated

from fastapi import APIRouter, Depends, status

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
    summary="Register user",
    description=(
        "Create a new user account. "
        "New users are assigned the default role `user`."
    ),
    responses={
        201: {
            "description": "User registered successfully."
        },
        409: {
            "description": (
                "Username or email is already registered."
            )
        },
        422: {
            "description": "Invalid registration data."
        },
    },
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

    return service.register_user(
        username=user.username,
        email=user.email,
        password=user.password,
    )


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user profile",
    description=(
        "Return the profile of the currently authenticated user."
    ),
    responses={
        200: {
            "description": "Current user profile returned."
        },
        401: {
            "description": "Authentication required."
        },
    },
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