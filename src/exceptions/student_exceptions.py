class StudentNotFoundException(Exception):
    """
    Raised when a student cannot be found.
    """

    def __init__(self, student_id: int):
        super().__init__(
            f"Student with ID {student_id} does not exist."
        )


class StudentAlreadyExistsException(Exception):
    """
    Raised when a student email already exists.
    """

    def __init__(self, email: str):
        super().__init__(
            f"Student with email '{email}' already exists."
        )


class InvalidGPAException(Exception):
    """
    Raised when GPA is outside the allowed range.
    """

    def __init__(self, gpa: float):
        super().__init__(
            f"GPA {gpa} is invalid. GPA must be between 0 and 10."
        )