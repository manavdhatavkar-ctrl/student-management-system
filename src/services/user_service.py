from src.core.security import hash_password, verify_password
from src.models.user import User
from src.repositories.user_repository import UserRepository

from src.exceptions.user_exceptions import (
    UsernameAlreadyExistsException,
    EmailAlreadyExistsException,
    InvalidCredentialsException,
)


class UserService:
    """
    Handles business logic related to users and authentication.
    """

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register_user(
        self,
        username: str,
        email: str,
        password: str,
    ) -> User:
        """
        Register a new user.
        """

        # Check if username already exists
        existing_username = self.repository.get_by_username(
            username
        )

        if existing_username:
            raise UsernameAlreadyExistsException(
                username
            )

        # Check if email already exists
        existing_email = self.repository.get_by_email(
            email
        )

        if existing_email:
            raise EmailAlreadyExistsException(
                email
            )

        # Hash password before storing it
        hashed_password = hash_password(password)

        # Create User object
        user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
        )

        # Save user to database
        return self.repository.create(user)

    def authenticate_user(
        self,
        email: str,
        password: str,
    ) -> User:
        """
        Authenticate a user using email and password.
        """

        # Find user by email
        user = self.repository.get_by_email(email)

        if user is None:
            raise InvalidCredentialsException()

        # Verify password
        password_valid = verify_password(
            password,
            user.hashed_password,
        )

        if not password_valid:
            raise InvalidCredentialsException()

        return user