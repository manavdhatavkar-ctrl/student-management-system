from uuid import uuid4

from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_register_user_success():
    unique_value = uuid4().hex[:8]

    payload = {
        "username": f"testuser_{unique_value}",
        "email": f"test_{unique_value}@example.com",
        "password": "Password123!",
    }

    response = client.post(
        "/users/register",
        json=payload,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["username"] == payload["username"]
    assert data["email"] == payload["email"]
    assert data["role"] == "user"

    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data

    assert "password" not in data
    assert "hashed_password" not in data

def test_login_success():
    unique_value = uuid4().hex[:8]

    user_payload = {
        "username": f"loginuser_{unique_value}",
        "email": f"login_{unique_value}@example.com",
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

    data = login_response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"

    assert isinstance(
        data["access_token"],
        str,
    )

    assert len(data["access_token"]) > 0

def test_login_wrong_password():
    unique_value = uuid4().hex[:8]

    user_payload = {
        "username": f"wrongpass_{unique_value}",
        "email": f"wrongpass_{unique_value}@example.com",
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
            "password": "WrongPassword123!",
        },
    )

    assert login_response.status_code == 401

    assert login_response.json() == {
        "detail": "Invalid email or password."
    }

def test_get_current_user():
    unique_value = uuid4().hex[:8]

    user_payload = {
        "username": f"currentuser_{unique_value}",
        "email": f"currentuser_{unique_value}@example.com",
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

    me_response = client.get(
        "/users/me",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert me_response.status_code == 200

    data = me_response.json()

    assert data["username"] == user_payload["username"]
    assert data["email"] == user_payload["email"]
    assert data["role"] == "user"

    assert "password" not in data
    assert "hashed_password" not in data

def test_get_current_user_without_token():
    response = client.get("/users/me")

    assert response.status_code == 401

    assert response.json() == {
        "detail": "Not authenticated"
    }