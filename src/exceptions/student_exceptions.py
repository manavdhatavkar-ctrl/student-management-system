class StudentNotFoundError(Exception):
    """
    Raised when a student cannot be found.
    """

    def __init__(self, student_id: int):
        super().__init__(
            f"Student with ID {student_id} does not exist."
        )


class StudentAlreadyExistsError(Exception):
    """
    Raised when a student email already exists.
    """

    def __init__(self):
        super().__init__(
            "Student with this email already exists."
        )


class InvalidGPAError(Exception):
    """
    Raised when GPA is outside the allowed range.
    """

    def __init__(self):
        super().__init__(
            "GPA must be between 0 and 10."
        )