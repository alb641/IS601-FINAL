# tests/e2e/test_e2e.py
from uuid import uuid4
import pytest  # Import the pytest framework for writing and running tests
from playwright.sync_api import expect

# The following decorators and functions define E2E tests for the FastAPI calculator application.

@pytest.mark.e2e
def test_hello_world(page, fastapi_server):
    """
    Test that the homepage displays "Hello World".

    This test verifies that when a user navigates to the homepage of the application,
    the main header (`<h1>`) correctly displays the text "Hello World". This ensures
    that the server is running and serving the correct template.
    """
    # Navigate the browser to the homepage URL of the FastAPI application.
    page.goto('http://localhost:8000')
    
    # Use an assertion to check that the text within the first <h1> tag is exactly "Hello World".
    # If the text does not match, the test will fail.
    assert page.inner_text('h1') == 'Hello World'

@pytest.mark.e2e
def test_calculator_add(page, fastapi_server):
    """
    Test the addition functionality of the calculator.

    This test simulates a user performing an addition operation using the calculator
    on the frontend. It fills in two numbers, clicks the "Add" button, and verifies
    that the result displayed is correct.
    """
    # Navigate the browser to the homepage URL of the FastAPI application.
    page.goto('http://localhost:8000')
    
    # Fill in the first number input field (with id 'a') with the value '10'.
    page.fill('#a', '10')
    
    # Fill in the second number input field (with id 'b') with the value '5'.
    page.fill('#b', '5')
    
    # Click the button that has the exact text "Add". This triggers the addition operation.
    page.click('button:text("Add")')
    
    # Use an assertion to check that the text within the result div (with id 'result') is exactly "Result: 15".
    # This verifies that the addition operation was performed correctly and the result is displayed as expected.
    expect(page.locator('#result')).to_have_text('Result: 15', timeout=10000)

@pytest.mark.e2e
def test_calculator_divide_by_zero(page, fastapi_server):
    """
    Test the divide by zero functionality of the calculator.

    This test simulates a user attempting to divide a number by zero using the calculator.
    It fills in the numbers, clicks the "Divide" button, and verifies that the appropriate
    error message is displayed. This ensures that the application correctly handles invalid
    operations and provides meaningful feedback to the user.
    """
    # Navigate the browser to the homepage URL of the FastAPI application.
    page.goto('http://localhost:8000')
    
    # Fill in the first number input field (with id 'a') with the value '10'.
    page.fill('#a', '10')
    
    # Fill in the second number input field (with id 'b') with the value '0', attempting to divide by zero.
    page.fill('#b', '0')
    
    # Click the button that has the exact text "Divide". This triggers the division operation.
    page.click('button:text("Divide")')
    
    # Use an assertion to check that the text within the result div (with id 'result') is exactly
    # "Error: Cannot divide by zero!". This verifies that the application handles division by zero
    # gracefully and displays the correct error message to the user.
    expect(page.locator('#result')).to_have_text(
        'Error: Cannot divide by zero!',
        timeout=10000
    )

@pytest.mark.e2e
def test_register_and_login_flow(page, fastapi_server, setup_test_database):
    """Test registration, incorrect login, and successful login."""

    user_id = uuid4().hex[:10]
    username = f"testuser{user_id}"
    email = f"{username}@example.com"
    password = "SecurePass123"

    # Open registration page
    page.goto("http://127.0.0.1:8000/register")
    expect(page.locator("h1")).to_have_text("Create Account")

    # Complete registration form
    page.fill("#first_name", "Test")
    page.fill("#last_name", "User")
    page.fill("#email", email)
    page.fill("#username", username)
    page.fill("#password", password)
    page.click('button[type="submit"]')

    # Confirm registration
    expect(page.locator("#message")).to_contain_text(
        "Registration successful",
        timeout=10000
    )

    # Open login page
    page.goto("http://127.0.0.1:8000/login")

    # Incorrect password should be rejected
    page.fill("#username", username)
    page.fill("#password", "WrongPass123")
    page.click('button[type="submit"]')

    expect(page.locator("#message")).to_contain_text(
        "Invalid username or password",
        timeout=10000
    )

    # Correct password should work
    page.fill("#password", password)
    page.click('button[type="submit"]')

    expect(page.locator("#message")).to_have_text(
        "Login successful!",
        timeout=10000
    )

    # Confirm JWT was saved in browser storage
    token = page.evaluate("localStorage.getItem('access_token')")
    assert token is not None
    assert len(token) > 0


@pytest.mark.e2e
def test_registration_rejects_short_password(
    page, fastapi_server, setup_test_database
):
    """Test that the registration page rejects a short password."""

    page.goto("http://127.0.0.1:8000/register")

    page.fill("#first_name", "Test")
    page.fill("#last_name", "User")
    page.fill("#email", "shortpassword@example.com")
    page.fill("#username", "shortpassworduser")
    page.fill("#password", "Ab1")

    page.click('button[type="submit"]')

    expect(page.locator("#message")).to_contain_text(
        "Password must be at least 6 characters",
        timeout=5000
    )


# ============================================================
# Module 14: BREAD E2E Tests
# ============================================================

def create_logged_in_test_user(page):
    """Register a unique test user and return an authentication token."""

    user_id = uuid4().hex[:10]
    username = f"breaduser{user_id}"
    password = "SecurePass123"

    registration = page.request.post(
        "http://127.0.0.1:8000/users/register",
        data={
            "first_name": "Bread",
            "last_name": "Tester",
            "email": f"{username}@example.com",
            "username": username,
            "password": password
        }
    )

    assert registration.status == 201, registration.text()

    login = page.request.post(
        "http://127.0.0.1:8000/users/login",
        data={
            "username": username,
            "password": password
        }
    )

    assert login.status == 200, login.text()

    return login.json()["access_token"]


@pytest.mark.e2e
def test_bread_create_read_update_delete(
    page, setup_test_database, fastapi_server
):
    """Test the complete BREAD workflow through the frontend."""

    token = create_logged_in_test_user(page)

    page.goto("http://127.0.0.1:8000")

    page.evaluate(
        "(token) => localStorage.setItem('access_token', token)",
        token
    )

    page.reload()

    # ADD: Create a calculation
    page.fill("#bread-a", "10")
    page.fill("#bread-b", "5")
    page.select_option("#bread-type", "Add")
    page.click("#save-calculation")

    expect(page.locator("#calculations-list")).to_contain_text(
        "15", timeout=10000
    )

    # READ: View the saved calculation
    row = page.locator("#calculations-list tr").first

    row.get_by_role("button", name="View").click()

    expect(page.locator("#calculation-details")).to_have_text(
        "10 Add 5 = 15"
    )

    # EDIT: Change the calculation
    row.get_by_role("button", name="Edit").click()

    page.fill("#bread-b", "10")
    page.select_option("#bread-type", "Multiply")
    page.click("#save-calculation")

    expect(page.locator("#calculations-list")).to_contain_text(
        "100", timeout=10000
    )

    expect(page.locator("#calculations-list")).to_contain_text(
        "Multiply"
    )

    # DELETE: Remove the calculation
    row = page.locator("#calculations-list tr").first

    page.once("dialog", lambda dialog: dialog.accept())

    row.get_by_role("button", name="Delete").click()

    expect(page.locator("#calculations-list")).to_contain_text(
        "No saved calculations yet.", timeout=10000
    )


@pytest.mark.e2e
def test_bread_rejects_division_by_zero(
    page, setup_test_database, fastapi_server
):
    """Test frontend validation for division by zero."""

    token = create_logged_in_test_user(page)

    page.goto("http://127.0.0.1:8000")

    page.evaluate(
        "(token) => localStorage.setItem('access_token', token)",
        token
    )

    page.reload()

    page.fill("#bread-a", "10")
    page.fill("#bread-b", "0")
    page.select_option("#bread-type", "Divide")

    page.click("#save-calculation")

    expect(page.locator("#bread-message")).to_have_text(
        "Cannot divide by zero."
    )

    expect(page.locator("#calculations-list")).to_contain_text(
        "No saved calculations yet."
    )


@pytest.mark.e2e
def test_calculations_are_private_to_each_user(
    page, setup_test_database, fastapi_server
):
    """Verify users cannot browse or retrieve another user's calculations."""

    # Create two separate accounts
    user_one_token = create_logged_in_test_user(page)
    user_two_token = create_logged_in_test_user(page)

    # User One creates a calculation
    create_response = page.request.post(
        "http://127.0.0.1:8000/calculations",
        headers={
            "Authorization": f"Bearer {user_one_token}"
        },
        data={
            "a": 10,
            "b": 5,
            "type": "Add"
        }
    )

    assert create_response.status == 201

    calculation_id = create_response.json()["id"]

    # User Two should see an empty calculation history
    user_two_headers = {
        "Authorization": f"Bearer {user_two_token}"
    }

    list_response = page.request.get(
        "http://127.0.0.1:8000/calculations",
        headers=user_two_headers
    )

    assert list_response.status == 200
    assert list_response.json() == []

    # User Two should not be able to retrieve User One's calculation
    read_response = page.request.get(
        f"http://127.0.0.1:8000/calculations/{calculation_id}",
        headers=user_two_headers
    )

    assert read_response.status == 404

    # An unauthenticated user should not access calculations
    unauthorized_response = page.request.get(
        "http://127.0.0.1:8000/calculations"
    )

    assert unauthorized_response.status in (401, 403)
