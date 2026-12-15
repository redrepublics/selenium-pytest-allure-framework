# Selenium Pytest Allure Framework

A Python-based UI test automation framework built with Selenium WebDriver, Pytest, and Allure.

The project demonstrates UI test automation practices, including parametrized testing, reusable page methods, test data management, and automated reporting.

## Tech Stack

- **Python** — programming language
- **Selenium WebDriver** — browser automation
- **Pytest** — test framework
- **Allure** — test reporting
- **Git** — version control

## Project Structure

```text
selenium-pytest-allure-framework/
│
├── data/
│   ├── __init__.py
│   └── auth_data.py
│
├── pages/
│   ├── __init__.py
│   └── base_page.py
│
├── testpaths/
│   ├── __init__.py
│   └── test_login.py
│
├── locators/
│   └── login_page_locators.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Test Application

The framework uses [SauceDemo](https://www.saucedemo.com/) as the demo application for UI automation testing.

## Implemented Features

- Browser initialization and teardown using Pytest fixtures
- Reusable methods for browser interaction
- Centralized test data management
- Page element locators
- Parametrized login tests
- Multiple user authentication scenarios
- Pytest markers for test categorization
- Allure test reporting

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/selenium-pytest-allure-framework.git
```

Navigate to the project directory:

```bash
cd selenium-pytest-allure-framework
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**
```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Tests

Run all tests:

```bash
pytest
```

Run tests with a specific marker:

```bash
pytest -m smoke
```

Run authorization tests:

```bash
pytest -m authorization
```

Run negative tests:

```bash
pytest -m "authorization and negative"
```

## Allure Reports

Generate test results:

```bash
pytest --alluredir=allure-results
```

Open the Allure report:

```bash
allure serve allure-results
```

## Project Goals

The main goal of this project is to develop practical skills in Python test automation and demonstrate knowledge of:

- UI test automation
- Selenium WebDriver
- Pytest fixtures and parametrization
- Page Object Model principles
- Test organization and maintainability
- Automated test reporting

---

**Project Status:** In Progress