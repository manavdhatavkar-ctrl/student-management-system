class UsernameAlreadyExistsException(Exception):
    """
    Raised when a username is already registered.
    """

    def __init__(self, username: str):
        super().__init__(
            f"Username '{username}' is already taken."
        )


class EmailAlreadyExistsException(Exception):
    """
    Raised when an email is already registered.
    """

    def __init__(self, email: str):
        super().__init__(
            f"Email '{email}' is already registered."
        )


class InvalidCredentialsException(Exception):
    """
    Raised when login credentials are invalid.
    """

    def __init__(self):
        super().__init__(
            "Invalid email or password."
        )