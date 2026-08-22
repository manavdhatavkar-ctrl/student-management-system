from pathlib import Path
import os

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")


# Database configuration

DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")


if not DB_HOST:
    raise RuntimeError(
        "DB_HOST is not configured."
    )

if not DB_USER:
    raise RuntimeError(
        "DB_USER is not configured."
    )

if not DB_PASSWORD:
    raise RuntimeError(
        "DB_PASSWORD is not configured."
    )

if not DB_NAME:
    raise RuntimeError(
        "DB_NAME is not configured."
    )


# Test database configuration

TEST_DB_NAME = os.getenv("TEST_DB_NAME")

if not TEST_DB_NAME:
    raise RuntimeError(
        "TEST_DB_NAME is not configured."
    )


# JWT configuration

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not JWT_SECRET_KEY:
    raise RuntimeError(
        "JWT_SECRET_KEY is not configured."
    )


JWT_ALGORITHM = os.getenv(
    "JWT_ALGORITHM",
    "HS256",
)


JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv(
        "JWT_ACCESS_TOKEN_EXPIRE_MINUTES",
        "30",
    )
)