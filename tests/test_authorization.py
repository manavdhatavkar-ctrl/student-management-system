from uuid import uuid4

from fastapi.testclient import TestClient

from src.main import app
from src.repositories.user_repository import UserRepository

from tests.database import TestingSessionLocal


client = TestClient(app)


def create_and_login_user():
    unique_value = uuid4().hex[:8]

    user_payload = {
        "username": f"user_{unique_value}",
        "email": f"user_{unique_value}@example.com",
        "password": "Password123!",
    }

    register_response = client.post(
        "/users/register",
        json=user_payload,
    )

    assert register_response.status_code == 201

    login_response = client.post(
        "/auth/login",
        data={
            "username": user_payload["email"],
            "password": user_payload["password"],
        },
    )

    assert login_response.status_code == 200

    access_token = login_response.json()["access_token"]

    return user_payload, access_token

def create_and_login_admin():
    unique_value = uuid4().hex[:8]

    user_payload = {
        "username": f"admin_{unique_value}",
        "email": f"admin_{unique_value}@example.com",
        "password": "Password123!",
    }

    register_response = client.post(
        "/users/register",
        json=user_payload,
    )

    assert register_response.status_code == 201

    db = TestingSessionLocal()

    try:
        repository = UserRepository(db)

        user = repository.get_by_email(
            user_payload["email"]
        )

        assert user is not None

        user.role = "admin"

        repository.update(user)

    finally:
        db.close()

    login_response = client.post(
        "/auth/login",
        data={
            "username": user_payload["email"],
            "password": user_payload["password"],
        },
    )

    assert login_response.status_code == 200

    access_token = login_response.json()["access_token"]

    return user_payload, access_token




def test_normal_user_can_get_students():
    _, access_token = create_and_login_user()

    response = client.get(
        "/students",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

def test_normal_user_cannot_create_student():
    _, access_token = create_and_login_user()

    unique_value = uuid4().hex[:8]

    student_payload = {
        "first_name": "Authorization",
        "last_name": "Test",
        "email": f"student_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 8.5,
    }

    response = client.post(
        "/students",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 403

    assert response.json() == {
        "detail": "Admin access required."
    }

def test_normal_user_cannot_update_student():
    _, access_token = create_and_login_user()

    unique_value = uuid4().hex[:8]

    student_payload = {
        "first_name": "Updated",
        "last_name": "Student",
        "email": f"updated_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 8.7,
    }

    response = client.put(
        "/students/1",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 403

    assert response.json() == {
        "detail": "Admin access required."
    }

def test_normal_user_cannot_delete_student():
    _, access_token = create_and_login_user()

    response = client.delete(
        "/students/1",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 403

    assert response.json() == {
        "detail": "Admin access required."
    }

def test_admin_can_create_student():
    _, access_token = create_and_login_admin()

    unique_value = uuid4().hex[:8]

    student_payload = {
        "first_name": "Admin",
        "last_name": "Created",
        "email": f"admin_student_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 8.8,
    }

    response = client.post(
        "/students",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["first_name"] == student_payload["first_name"]
    assert data["last_name"] == student_payload["last_name"]
    assert data["email"] == student_payload["email"]
    assert data["course"] == student_payload["course"]
    assert data["enrollment_year"] == student_payload["enrollment_year"]

    assert "id" in data

def test_admin_can_update_student():
    _, access_token = create_and_login_admin()

    unique_value = uuid4().hex[:8]

    create_payload = {
        "first_name": "Before",
        "last_name": "Update",
        "email": f"before_update_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 8.0,
    }

    create_response = client.post(
        "/students",
        json=create_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert create_response.status_code == 201

    student_id = create_response.json()["id"]

    update_payload = {
        "first_name": "After",
        "last_name": "Update",
        "email": f"after_update_{unique_value}@example.com",
        "course": "Artificial Intelligence",
        "enrollment_year": 2026,
        "gpa": 9.1,
    }

    update_response = client.put(
        f"/students/{student_id}",
        json=update_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert update_response.status_code == 200

    data = update_response.json()

    assert data["id"] == student_id
    assert data["first_name"] == update_payload["first_name"]
    assert data["last_name"] == update_payload["last_name"]
    assert data["email"] == update_payload["email"]
    assert data["course"] == update_payload["course"]
    assert data["enrollment_year"] == update_payload["enrollment_year"]

def test_admin_can_delete_student():
    _, access_token = create_and_login_admin()

    unique_value = uuid4().hex[:8]

    student_payload = {
        "first_name": "Delete",
        "last_name": "Test",
        "email": f"delete_test_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 8.4,
    }

    create_response = client.post(
        "/students",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert create_response.status_code == 201

    student_id = create_response.json()["id"]

    delete_response = client.delete(
        f"/students/{student_id}",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert delete_response.status_code == 204

    get_response = client.get(
        f"/students/{student_id}",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert get_response.status_code == 404