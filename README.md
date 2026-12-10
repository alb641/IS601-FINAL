# IS601 Final Project — FastAPI Calculator with Calculation Analytics Dashboard

## Project Overview

This project extends the FastAPI Calculator application by implementing full BREAD (Browse, Read, Edit, Add, Delete) functionality for authenticated users and introducing a Calculation Analytics Dashboard.

Building on the registration and JWT authentication functionality, the application allows users to create, manage, and analyze their saved calculations through a browser-based interface.

The application uses FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication to ensure calculations are securely stored and accessed according to the logged-in user.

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

The application supports four calculator operations:

- Addition
- Subtraction
- Multiplication
- Division

### Calculation BREAD Operations

Authenticated users can manage their saved calculations through the browser interface.

The application supports all five BREAD operations:

- Browse: View the logged-in user's saved calculation history.
- Read: Retrieve and display an individual calculation.
- Edit: Update an existing calculation and recalculate its result.
- Add: Create and save a new calculation.
- Delete: Remove a saved calculation.

The calculation interface includes number inputs, an operation selector, calculation history, and individual View, Edit, and Delete actions.

Client-side validation prevents invalid numeric input and division by zero.

### User-Specific Data Access

Calculations are associated with the user who created them.

The backend uses JWT authentication to identify the logged-in user and restricts calculation access to that user's records.

Users cannot browse or retrieve another user's calculations through the protected API endpoints.

### PostgreSQL Persistence

SQLAlchemy models manage user and calculation records, while PostgreSQL stores application data.

Calculation records include the input values, operation, result, creation timestamp, and associated user.

### Calculation Analytics Dashboard

The final project introduces an authenticated Calculation Analytics Dashboard that summarizes the logged-in user's calculation history.

The dashboard displays:

- Total Calculations: Number of calculations completed.
- Average Result: Average of the user's saved calculation results.
- Most Used Operation: The operation used most frequently.
- Largest Result: Highest saved calculation result.
- Operation Breakdown: Number of Add, Subtract, Multiply, and Divide calculations.

The analytics endpoint retrieves calculations belonging to the authenticated user and generates the statistics.

API endpoint: 'GET /calculations/summary'

The dashboard refreshes automatically after calculations are created, edited, or deleted.

The dashboard also handles users with no saved calculation history.

## Installation and Setup

### 1. Clone the Repository

git clone https://github.com/alb641/IS601-FINAL.git
cd IS601-FINAL


### 2. Create a Virtual Environment

On Windows PowerShell:

python -m venv venv
.\venv\Scripts\Activate.ps1


### 3. Install Dependencies

python -m pip install --upgrade pip
pip install -r requirements.txt


### 4. Configure Environment Variables

Configure the following environment variables:

- `DATABASE_URL`
- `TEST_DATABASE_URL`
- `SECRET_KEY`

Use a dedicated test database for automated testing. Keep `.env` and all secret values out of version control.

### 5. Start PostgreSQL

Start the PostgreSQL service using the Docker Compose configuration:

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
- Analytics dashboard statistics
- Analytics dashboard authentication
- Empty calculation history
- Automatic analytics updates after calculation changes

Run the complete test suite:

python -m pytest -v


**Latest confirmed local test results:**

- 103 passed
- 1 skipped
- 0 failed
- 1 warning

## Docker and CI/CD

