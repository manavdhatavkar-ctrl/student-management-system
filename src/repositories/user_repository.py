from typing import Optional

from sqlalchemy.orm import Session

from src.models.user import User


class UserRepository:
    """
    Handles all database operations related to User.
    """

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: User) -> User:
        """
        Save a new user.
        """

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)

        return user

    def get_by_id(
        self,
        user_id: int,
    ) -> Optional[User]:
        """
        Retrieve a user by ID.
        """

        return (
            self.db
            .query(User)
            .filter(User.id == user_id)
            .first()
        )

    def get_by_username(
        self,
        username: str,
    ) -> Optional[User]:
        """
        Retrieve a user by username.
        """

        return (
            self.db
            .query(User)
            .filter(User.username == username)
            .first()
        )

    def get_by_email(
        self,
        email: str,
    ) -> Optional[User]:
        """
        Retrieve a user by email.
        """

        return (
            self.db
            .query(User)
            .filter(User.email == email)
            .first()
        )

    def update(
        self,
        user: User,
    ) -> User:
        """
        Update an existing user.
        """

        self.db.commit()
        self.db.refresh(user)

        return user

    def delete(
        self,
        user: User,
    ) -> None:
        """
        Delete a user.
        """

        self.db.delete(user)
        self.db.commit()