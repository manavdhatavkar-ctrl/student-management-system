from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StudentCreate(BaseModel):
    """
    Request body for creating a student.
    """

    first_name: str = Field(
        min_length=2,
        max_length=50,
        examples=["Manav"],
    )

    last_name: str = Field(
        min_length=2,
        max_length=50,
        examples=["Dhatavkar"],
    )

    email: EmailStr

    course: str = Field(
        min_length=2,
        max_length=100,
        examples=["Computer Engineering"],
    )

    enrollment_year: int = Field(
        ge=2000,
        le=2100,
        examples=[2026],
    )

    gpa: float = Field(
        ge=0,
        le=10,
        examples=[8.75],
    )


class StudentResponse(BaseModel):
    """
    Response returned to the client.
    """

    id: int
    first_name: str
    last_name: str
    email: EmailStr
    course: str
    enrollment_year: int
    gpa: float

    model_config = ConfigDict(from_attributes=True)