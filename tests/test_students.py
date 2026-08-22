from uuid import uuid4

from fastapi.testclient import TestClient

from src.main import app

from tests.test_authorization import (
    create_and_login_admin,
)


client = TestClient(app)

def create_test_student(
    access_token: str,
    first_name: str = "Student",
    last_name: str = "Test",
    course: str = "Computer Engineering",
    enrollment_year: int = 2026,
    gpa: float = 8.5,
):
    unique_value = uuid4().hex[:8]

    payload = {
        "first_name": first_name,
        "last_name": last_name,
        "email": f"student_{unique_value}@example.com",
        "course": course,
        "enrollment_year": enrollment_year,
        "gpa": gpa,
    }

    response = client.post(
        "/students",
        json=payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 201

    return response.json()

def test_get_student_by_id():
    _, access_token = create_and_login_admin()

    created_student = create_test_student(
        access_token
    )

    student_id = created_student["id"]

    response = client.get(
        f"/students/{student_id}",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == student_id
    assert data["email"] == created_student["email"]
    assert data["first_name"] == created_student["first_name"]
    assert data["last_name"] == created_student["last_name"]

def test_get_all_students():
    _, access_token = create_and_login_admin()

    first_student = create_test_student(
        access_token,
        first_name="First",
    )

    second_student = create_test_student(
        access_token,
        first_name="Second",
    )

    response = client.get(
        "/students",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)

    student_ids = [
        student["id"]
        for student in data
    ]

    assert first_student["id"] in student_ids
    assert second_student["id"] in student_ids

def test_get_student_not_found():
    _, access_token = create_and_login_admin()

    response = client.get(
        "/students/999999999",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 404

def test_count_students():
    _, access_token = create_and_login_admin()

    create_test_student(access_token)
    create_test_student(access_token)

    response = client.get(
        "/students/count",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "total_students" in data
    assert data["total_students"] >= 2

def test_student_exists():
    _, access_token = create_and_login_admin()

    created_student = create_test_student(
        access_token
    )

    student_id = created_student["id"]

    response = client.get(
        f"/students/{student_id}/exists",
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    assert response.json() == {
        "student_id": student_id,
        "exists": True,
    }




def test_search_students_by_name():
    _, access_token = create_and_login_admin()

    create_test_student(
        access_token,
        first_name="SearchAlpha",
    )

    create_test_student(
        access_token,
        first_name="SearchBeta",
    )

    response = client.get(
        "/students/search",
        params={
            "name": "SearchAlpha"
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 1

    assert any(
        student["first_name"] == "SearchAlpha"
        for student in data
    )

def test_filter_students_by_course():
    _, access_token = create_and_login_admin()

    create_test_student(
        access_token,
        course="Data Science",
    )

    create_test_student(
        access_token,
        course="Cyber Security",
    )

    response = client.get(
        "/students",
        params={
            "course": "Data Science"
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1

    assert all(
        student["course"] == "Data Science"
        for student in data
    )

def test_filter_students_by_enrollment_year():
    _, access_token = create_and_login_admin()

    create_test_student(
        access_token,
        enrollment_year=2024,
    )

    create_test_student(
        access_token,
        enrollment_year=2025,
    )

    response = client.get(
        "/students",
        params={
            "year": 2024
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1

    assert all(
        student["enrollment_year"] == 2024
        for student in data
    )

def test_filter_students_by_gpa():
    _, access_token = create_and_login_admin()

    create_test_student(
        access_token,
        gpa=7.0,
    )

    create_test_student(
        access_token,
        gpa=9.2,
    )

    response = client.get(
        "/students",
        params={
            "minimum_gpa": 9.0
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 1

    assert all(
        float(student["gpa"]) >= 9.0
        for student in data
    )




def test_sort_students_by_gpa_descending():
    _, access_token = create_and_login_admin()

    create_test_student(
        access_token,
        gpa=7.2,
    )

    create_test_student(
        access_token,
        gpa=9.4,
    )

    response = client.get(
        "/students",
        params={
            "sort_by": "gpa",
            "order": "desc",
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) >= 2

    gpas = [
        float(student["gpa"])
        for student in data
    ]

    assert gpas == sorted(
        gpas,
        reverse=True,
    )

def test_student_pagination():
    _, access_token = create_and_login_admin()

    create_test_student(access_token)
    create_test_student(access_token)
    create_test_student(access_token)

    response = client.get(
        "/students",
        params={
            "limit": 2,
            "offset": 0,
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 2

def test_duplicate_student_email():
    _, access_token = create_and_login_admin()

    unique_value = uuid4().hex[:8]

    student_payload = {
        "first_name": "Duplicate",
        "last_name": "Student",
        "email": f"duplicate_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 8.5,
    }

    first_response = client.post(
        "/students",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert first_response.status_code == 201

    second_response = client.post(
        "/students",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert second_response.status_code == 409

def test_invalid_student_gpa():
    _, access_token = create_and_login_admin()

    unique_value = uuid4().hex[:8]

    student_payload = {
        "first_name": "Invalid",
        "last_name": "GPA",
        "email": f"invalid_gpa_{unique_value}@example.com",
        "course": "Computer Engineering",
        "enrollment_year": 2026,
        "gpa": 11.0,
    }

    response = client.post(
        "/students",
        json=student_payload,
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code in {
        400,
        422,
    }








def test_invalid_pagination_limit():
    _, access_token = create_and_login_admin()

    response = client.get(
        "/students",
        params={
            "limit": 0,
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Limit must be at least 1."
    }

def test_pagination_limit_too_large():
    _, access_token = create_and_login_admin()

    response = client.get(
        "/students",
        params={
            "limit": 101,
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Limit cannot exceed 100."
    }

def test_invalid_sort_field():
    _, access_token = create_and_login_admin()

    response = client.get(
        "/students",
        params={
            "sort_by": "salary",
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Cannot sort by 'salary'."
    }

def test_invalid_sort_order():
    _, access_token = create_and_login_admin()

    response = client.get(
        "/students",
        params={
            "sort_by": "gpa",
            "order": "random",
        },
        headers={
            "Authorization": f"Bearer {access_token}"
        },
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Order must be either 'asc' or 'desc'."
    }

