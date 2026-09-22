# Student Management System API

A secure and maintainable REST API for managing students and users, built with **FastAPI**, **SQLAlchemy**, and **MySQL**.

The project follows a layered architecture and includes JWT authentication, role-based authorization, validation, centralized exception handling, automated testing, Swagger/OpenAPI documentation, and Docker support.

## Repository

[GitHub Repository](https://github.com/manavdhatavkar-ctrl/student-management-system)

## Features

### Student Management

- Create students
- Retrieve a student by ID
- Retrieve all students
- Update students
- Delete students
- Search students by first name
- Filter by course
- Filter by enrollment year
- Filter by minimum GPA
- Count total students
- Check whether a student exists
- Sort students by supported fields
- Paginate student results

### Authentication

- User registration
- Secure password hashing using bcrypt
- Login using email and password
- JWT access tokens
- Protected student endpoints
- Current-user profile endpoint

### Authorization

The API uses role-based access control.

**Authenticated User**

- View students
- Search students
- Filter students
- Sort students
- Paginate students
- Count students
- Check student existence

**Admin**

- All authenticated-user permissions
- Create students
- Update students
- Delete students

### Validation & Error Handling

- Pydantic request validation
- Email validation
- Name and course length validation
- Enrollment-year validation
- GPA validation
- Duplicate username detection
- Duplicate email detection
- Student-not-found handling
- Invalid credential handling
- Centralized custom exception handlers
- Proper HTTP status codes

### Testing

The project includes automated tests using:

- pytest
- FastAPI TestClient
- A dedicated MySQL test database

Current test suite:

```text
30 tests
30 passed
```

The test suite covers authentication, authorization, student CRUD, search, filtering, sorting, pagination, validation, and error handling.

### Docker

The application runs as a Dockerized multi-container system using Docker Compose:

```text
FastAPI Container
       |
       | Docker Network
       |
MySQL 8 Container
```

The MySQL database uses a persistent Docker volume.

## Architecture

The project follows a layered architecture:

```text
Client / Swagger UI
        |
        v
FastAPI Routes
        |
        v
Dependencies
        |
        v
Service Layer
        |
        v
Repository Layer
        |
        v
SQLAlchemy
        |
        v
MySQL
```

### Layer Responsibilities

**Routes**

Handle HTTP requests, request parameters, response models, authentication dependencies, authorization dependencies, and API documentation.

**Services**

Contain business logic and validation rules such as duplicate-email checks, GPA rules, pagination rules, sorting rules, and student existence checks.

**Repositories**

Handle database operations through SQLAlchemy.

**Schemas**

Define and validate API request and response structures using Pydantic.

**Models**

Define SQLAlchemy database models.

**Dependencies**

Provide database sessions, repositories, services, authenticated users, and admin authorization.

## Project Structure

```text
student-management-system/
│
├── src/
│   ├── api/
│   │   ├── dependencies.py
│   │   └── routes/
│   │       ├── auth_routes.py
│   │       ├── student_routes.py
│   │       └── user_routes.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   ├── core/
│   │   ├── jwt.py
│   │   ├── logger.py
│   │   └── security.py
│   │
│   ├── database/
│   │   ├── base.py
│   │   └── connection.py
│   │
│   ├── exceptions/
│   │   ├── student_exceptions.py
│   │   └── user_exceptions.py
│   │
│   ├── handlers/
│   │   └── exception_handlers.py
│   │
│   ├── models/
│   │   ├── student.py
│   │   └── user.py
│   │
│   ├── repositories/
│   │   ├── student_repository.py
│   │   └── user_repository.py
│   │
│   ├── schemas/
│   │   ├── student_schema.py
│   │   └── user_schema.py
│   │
│   ├── services/
│   │   ├── student_service.py
│   │   └── user_service.py
│   │
│   └── main.py
│
├── tests/
│   ├── database.py
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_authorization.py
│   ├── test_main.py
│   └── test_students.py
│
├── .dockerignore
├── .env
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── pytest.ini
├── requirements.txt
└── README.md
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | REST API framework |
| Pydantic | Request/response validation |
| SQLAlchemy | ORM and database access |
| MySQL | Relational database |
| PyMySQL | MySQL database driver |
| Passlib + bcrypt | Password hashing |
| python-jose | JWT handling |
| Uvicorn | ASGI server |
| pytest | Automated testing |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| Swagger / OpenAPI | API documentation |

## API Endpoints

### Authentication

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/auth/login` | Public | Authenticate and receive a JWT |

### Users

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/users/register` | Public | Register a new user |
| GET | `/users/me` | Authenticated | Get the current user's profile |

### Students

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/students` | Admin | Create a student |
| GET | `/students` | Authenticated | List, filter, sort, or paginate students |
| GET | `/students/search` | Authenticated | Search students by first name |
| GET | `/students/count` | Authenticated | Get total student count |
| GET | `/students/{id}` | Authenticated | Get one student |
| GET | `/students/{id}/exists` | Authenticated | Check whether a student exists |
| PUT | `/students/{id}` | Admin | Update a student |
| DELETE | `/students/{id}` | Admin | Delete a student |

## Student Query Options

The `GET /students` endpoint supports:

### Filter by course

```text
GET /students?course=Data%20Science
```

### Filter by enrollment year

```text
GET /students?year=2026
```

### Filter by minimum GPA

```text
GET /students?minimum_gpa=8.0
```

### Sort

```text
GET /students?sort_by=gpa&order=desc
```

Supported sort fields:

```text
first_name
last_name
email
course
enrollment_year
gpa
```

Supported sort orders:

```text
asc
desc
```

### Pagination

```text
GET /students?limit=10&offset=0
```

Pagination rules:

```text
1 <= limit <= 100
offset >= 0
```

> **Note:** The current `GET /students` implementation applies one query behavior by priority: course, enrollment year, minimum GPA, sorting, pagination, then all students. Multiple query behaviors are not combined in a single request.

## HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Resource created |
| 204 | Resource deleted |
| 400 | Invalid business or query input |
| 401 | Authentication required or credentials invalid |
| 403 | Authenticated user does not have permission |
| 404 | Resource not found |
| 409 | Duplicate or uniqueness conflict |
| 422 | Request validation failed |

## Environment Variables

Create a `.env` file in the project root.

Example structure:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_local_database_user
DB_PASSWORD=your_local_database_password
DB_NAME=student_management

TEST_DB_NAME=student_management_test

JWT_SECRET_KEY=your_long_random_secret
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

MYSQL_ROOT_PASSWORD=your_mysql_root_password
MYSQL_APP_USER=student_app
MYSQL_APP_PASSWORD=your_mysql_app_password
```

Do not commit `.env` to Git.

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/manavdhatavkar-ctrl/student-management-system.git
cd student-management-system
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create:

```text
.env
```

and provide the required database and JWT configuration.

### 5. Start the API

```powershell
uvicorn src.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

OpenAPI schema:

```text
http://127.0.0.1:8000/openapi.json
```

## Running Tests

The project uses a dedicated test database so automated tests do not operate on the development database.

Run the complete test suite:

```powershell
pytest -v
```

Expected result at this project milestone:

```text
30 passed
```

To run only the student tests:

```powershell
pytest tests/test_students.py -v
```

## Running with Docker

Docker Compose runs both the FastAPI application and MySQL database.

### 1. Start the containers

```powershell
docker compose up --build
```

The services are:

```text
student-management-api
student-management-db
```

The API is exposed on:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

MySQL is exposed to the host on:

```text
localhost:3307
```

Inside the Docker network, the FastAPI application connects to MySQL using:

```text
DB_HOST=db
DB_PORT=3306
```

### 2. Check container status

Open another terminal:

```powershell
docker compose ps
```

The MySQL service should report as healthy and the API should be running.

### 3. Stop the application

```powershell
docker compose down
```

The MySQL data volume is preserved.

To remove containers and the Docker database volume:

```powershell
docker compose down -v
```

Use `-v` only when you intentionally want to remove the Docker database data.

## Docker Architecture

```text
                    Browser
                       |
                       | HTTP :8000
                       v
        ┌────────────────────────────┐
        │ FastAPI Container          │
        │ student-management-api     │
        │                            │
        │ Uvicorn                    │
        │ FastAPI                    │
        │ SQLAlchemy                 │
        └──────────────┬─────────────┘
                       |
                       | MySQL :3306
                       |
                       v
        ┌────────────────────────────┐
        │ MySQL Container            │
        │ student-management-db     │
        │                            │
        │ MySQL 8.0                  │
        └──────────────┬─────────────┘
                       |
                       v
                 mysql_data
                 Docker Volume
```

## Authentication Flow

```text
User
 |
 | POST /auth/login
 v
OAuth2PasswordRequestForm
 |
 v
UserService
 |
 | Verify bcrypt password
 v
JWT creation
 |
 v
Access Token
```

For protected endpoints:

```text
Request
 |
 | Authorization: Bearer <token>
 v
OAuth2PasswordBearer
 |
 v
get_current_user()
 |
 | Decode JWT
 | Extract user ID
 | Load user from MySQL
 v
Authenticated User
```

Admin-only operations additionally use:

```text
require_admin()
```

## Exception Handling Flow

```text
Route
  |
  v
Service
  |
  v
Custom Exception
  |
  v
Global Exception Handler
  |
  v
HTTP JSON Response
```

Examples:

```text
StudentNotFoundException
        → 404

StudentAlreadyExistsException
        → 409

InvalidGPAException
        → 400

InvalidCredentialsException
        → 401
```

Pagination and sorting `ValueError` cases are handled locally by the student list route and converted into HTTP 400 responses.

## Development Principles

This project follows several backend engineering practices:

- Layered architecture
- Separation of HTTP, business logic, and database access
- Dependency injection
- Request validation with Pydantic
- Repository pattern for database access
- Secure password hashing
- JWT-based authentication
- Role-based authorization
- Centralized application exception handling
- Dedicated test database
- Automated regression testing
- Environment-based configuration
- Git secret protection
- Docker containerization
- OpenAPI/Swagger documentation

## Current Project Status

```text
FastAPI REST API                 ✅
MySQL + SQLAlchemy               ✅
Student CRUD                     ✅
Search / Filtering               ✅
Sorting / Pagination             ✅
Validation                       ✅
Exception Handling               ✅
Logging                          ✅
User Registration                ✅
Password Hashing                 ✅
JWT Authentication              ✅
Protected APIs                   ✅
Role-Based Authorization         ✅
Automated Testing                ✅
30 Passing Tests                 ✅
Dedicated Test Database          ✅
Configuration Cleanup            ✅
Code Quality Review              ✅
Swagger / OpenAPI                ✅
Docker + Docker Compose          ✅
```

## Project Goal

The project started as a student-management backend and was developed into a more complete backend engineering project covering:

```text
API Development
      ↓
Database Integration
      ↓
Clean Architecture
      ↓
Authentication
      ↓
Authorization
      ↓
Validation
      ↓
Automated Testing
      ↓
Configuration & Security
      ↓
API Documentation
      ↓
Dockerization
```

The project is intended to demonstrate practical backend development concepts rather than only basic CRUD functionality.

## License

This project is an educational and portfolio project.
