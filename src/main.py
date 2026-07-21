from sqlalchemy import text

from src.database.connection import engine


def test_database_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT VERSION();"))

            version = result.fetchone()

            print("=" * 50)
            print("✅ Database Connected Successfully!")
            print(f"MySQL Version: {version[0]}")
            print("=" * 50)

    except Exception as error:
        print("=" * 50)
        print("❌ Database Connection Failed!")
        print(error)
        print("=" * 50)


if __name__ == "__main__":
    test_database_connection()