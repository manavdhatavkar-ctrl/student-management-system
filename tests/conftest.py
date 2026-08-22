import pytest

from src.api.dependencies import get_db
from src.database.base import Base
from src.main import app

from src.models.student import Student
from src.models.user import User

from tests.database import (
    TestingSessionLocal,
    test_engine,
)


def override_get_db():
    """
    Provide a database session connected to
    the dedicated test database.
    """

    db = TestingSessionLocal()

    try:
        yield db

    finally:
        db.close()


@pytest.fixture(
    scope="session",
    autouse=True,
)
def setup_test_database():
    """
    Prepare the test database before the test suite
    and clean it after the suite finishes.
    """

    Base.metadata.drop_all(
        bind=test_engine
    )

    Base.metadata.create_all(
        bind=test_engine
    )

    app.dependency_overrides[get_db] = override_get_db

    yield

    app.dependency_overrides.clear()

    Base.metadata.drop_all(
        bind=test_engine
    )