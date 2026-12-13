# Playwright E2E Demo

[![Playwright Tests](https://github.com/Nnegar/playwright-e2e-demo/actions/workflows/ci.yaml/badge.svg?branch=main)](https://github.com/Nnegar/playwright-e2e-demo/actions/workflows/ci.yaml)

A Python test automation project using Playwright and pytest to validate end-to-end user workflows on [SauceDemo](https://www.saucedemo.com/) and API pagination on [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

The project demonstrates the Page Object Model, reusable fixtures, parametrized testing, API testing, and continuous integration with GitHub Actions.

## Tech Stack

- Python 3.12
- Playwright
- pytest
- pytest-playwright
- Chromium
- GitHub Actions

## Test Coverage

10 test functions covering 15 test cases, including parametrized scenarios.

### Login

- Successful login with valid credentials.
- Invalid login: incorrect password, locked account, missing username, and missing password.

### Inventory and Cart

- Cart badge updates when adding and removing a product.
- Logout and prevention of unauthorized inventory access.
- Product price sorting from low to high.
- Exact cart contents after adding two products.
- Known price-sorting defect for `problem_user`, marked as strict `xfail`.

### Checkout

- Complete checkout, including item prices, subtotal, tax, final total, and order confirmation.
- Required-field validation for first name, last name, and postal code.

### API

- Pagination validation on JSONPlaceholder:
  - Successful HTTP response.
  - Correct number of returned records.
  - Exact comment IDs and ordering.
  - Total record count from response headers.

### Latest Local Validation

- 14 passed, 1 expected failure.
- Five consecutive successful full-suite runs.

## Project Structure

```text
playwright-e2e-demo/
├── .github/
│   └── workflows/
│       └── ci.yaml
├── pages/
│   ├── __init__.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_checkout.py
│   └── test_api.py
├── conftest.py
├── explore.http
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Nnegar/playwright-e2e-demo.git
cd playwright-e2e-demo
```

### 2. Create and activate a virtual environment

Linux / WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
python -m playwright install --with-deps chromium
```

### 4. Run the tests

Run the entire suite:

```bash
pytest
```

Run with a visible browser:

```bash
pytest --headed
```

Run only the API test:

```bash
pytest tests/test_api.py -v
```

List all collected test cases:

```bash
pytest --collect-only -q
```

## Continuous Integration

GitHub Actions runs the test suite on:

- Pushes to the `main` branch.
- Pull requests targeting `main`.
- Manual workflow triggers.

The workflow installs Python 3.12, project dependencies, and Chromium before executing the full test suite.

Screenshots and Playwright traces are retained on test failure. When the workflow fails, the `test-results/` directory is uploaded as a GitHub Actions artifact named `playwright-results` for debugging.

## Design Choices

### Page Object Model

Page objects separate UI locators and interactions from test logic, improving readability, maintainability, and reusability.

### Locator Strategy

Dedicated `data-test` attributes are preferred over fragile CSS paths. Semantic role-based locators are also used, such as the Open Menu button:

```python
page.get_by_role("button", name="Open Menu")
```

### Reusable Fixtures

pytest fixtures provide public demo credentials and reusable authenticated page setup, reducing duplication across tests.

The API fixture creates and disposes of a dedicated `APIRequestContext`.

### Synchronization

Playwright's auto-waiting behavior and retrying assertions are used instead of hardcoded sleep statements.

### Parametrization

Multiple input combinations and expected error messages are tested using `pytest.mark.parametrize`, avoiding duplicate test functions.

### Assertion Strategy

Playwright's `expect` assertions validate UI state, while Python's `assert` statements validate extracted values, calculations, and API responses.

### Known Defect Handling

The known price-sorting defect for `problem_user` is tracked using strict `xfail`, restricted to assertion failures.

An unexpected pass fails the test suite, indicating that the expected-failure marker needs to be reviewed.

### UI vs. API Testing

UI tests cover critical user journeys, including login, cart management, and checkout.

API testing validates pagination directly, providing faster execution and precise validation without depending on browser rendering.

### API Exploration

The `explore.http` file contains a sample HTTP request used to inspect the API response before implementing automated assertions.

## Project Status

Personal test automation portfolio project.

All tests use publicly available demo applications, APIs, and credentials. No proprietary systems, private data, or sensitive credentials are involved.