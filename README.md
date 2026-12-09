
# IS601 Module 14 — FastAPI Calculator BREAD Operations

## Project Overview

Module 14 extends the FastAPI Calculator application by implementing full BREAD (Browse, Read, Edit, Add, Delete) functionality for authenticated users.

Building on the registration and JWT authentication functionality from Module 13, this module allows users to create and manage their own saved calculations through a browser-based interface.

The application uses FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication to ensure calculations are stored and accessed according to the logged-in user.

## Technologies Used

- Python 3.13 and FastAPI
- PostgreSQL and SQLAlchemy
- Pydantic
- JWT authentication
- Password hashing with bcrypt
- HTML, CSS, and JavaScript
- Docker and Docker Compose
- pytest and Playwright
- GitHub Actions CI/CD
- Trivy security scanning

## Application Features

### User Registration

Users can access the registration page at '/register'.

The registration form collects:
- First name
- Last name
- Email
- Username
- Password

Client-side validation checks that passwords contain at least six characters, an uppercase letter, a lowercase letter, and a number.

The backend validates registration data and securely hashes passwords before storing them in PostgreSQL.

API endpoint: 'POST /users/register'

### User Login

Users can access the login page at '/login'.

Users authenticate using their username or email and password. Successful authentication returns a JWT access token, which the browser stores in local storage.

API endpoint: 'POST /users/login'

Incorrect login credentials return an HTTP 401 response.

### Calculator Functionality

The application retains its original calculator operations:

- Addition
- Subtraction
- Multiplication
- Division

### Calculation BREAD Operations

Authenticated users can manage their saved calculations through the browser interface.

The application supports all five BREAD operations:

- **Browse:** View the logged-in user's saved calculation history.
- **Read:** Retrieve and display an individual calculation.
- **Edit:** Update an existing calculation and recalculate its result.
- **Add:** Create and save a new calculation.
- **Delete:** Remove a saved calculation.

The calculation interface includes number inputs, an operation selector, calculation history, and individual View, Edit, and Delete actions.

Client-side validation prevents invalid numeric input and division by zero.

### User-Specific Data Access

Calculations are associated with the user who created them.

The backend uses JWT authentication to identify the logged-in user and restricts calculation access to that user's records.

Users cannot browse or retrieve another user's calculations through the protected API endpoints.

### PostgreSQL Persistence

SQLAlchemy models manage user and calculation records, while PostgreSQL stores application data.

Calculation records include the input values, operation, result, creation timestamp, and associated user.

## Installation and Setup

### 1. Clone the Repository

git clone https://github.com/alb641/IS601-MOD14.git
cd IS601-MOD14


### 2. Create a Virtual Environment

On Windows PowerShell:

python -m venv venv
.\venv\Scripts\Activate.ps1


### 3. Install Dependencies

pip install -r requirements.txt


### 4. Configure Environment Variables

Configure the following environment variables:

- `DATABASE_URL`
- `TEST_DATABASE_URL`
- `SECRET_KEY`

Use a dedicated test database for automated testing. Keep '.env' and all secret values out of version control.

### 5. Start PostgreSQL

Start the PostgreSQL service using the Docker Compose configuration appropriate for your local environment.

docker compose up -d


### 6. Start FastAPI

python -m uvicorn main:app --reload

Application: http://127.0.0.1:8000
Registration: http://127.0.0.1:8000/register
Login: http://127.0.0.1:8000/login
Swagger API Documentation: http://127.0.0.1:8000/docs

## Automated Testing

The project uses pytest and Playwright to test application functionality.

End-to-end tests cover:

- Homepage and original calculator functionality
- Successful user registration
- Incorrect login credentials
- Successful login and JWT token storage
- Client-side rejection of short passwords
- Creating and browsing saved calculations
- Retrieving individual calculations
- Editing existing calculations
- Deleting saved calculations
- Client-side division-by-zero validation
- User-specific calculation access
- Unauthorized access restrictions

Run the complete test suite:

python -m pytest -q


**Latest confirmed local test results:**
- 99 passed
- 1 skipped
- 0 failed
- 83% overall code coverage

## Docker and CI/CD

Docker and Docker Compose provide a containerized application and PostgreSQL environment.

GitHub Actions automates:
- Dependency installation
- Automated testing
- Security scanning with Trivy
- Docker image publishing to Docker Hub

The deployment workflow publishes the Module 14 Docker image after the testing and security jobs succeed.

Docker Hub: https://hub.docker.com/r/aliyahb4/is601-mod14

## Repository

**GitHub:** https://github.com/alb641/IS601-MOD14
