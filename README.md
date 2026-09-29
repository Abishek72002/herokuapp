## Project Overview
[![Tests](https://github.com/Abishek72002/herokuapp/actions/workflows/test.yml/badge.svg?branch=master)](https://github.com/Abishek72002/herokuapp/actions/workflows/test.yml)
This project automates The Internet – Heroku App, a web application designed for practicing and 
enhancing web automation skills.

The framework is built using Selenium with Python, following the Page Object Model (POM) design pattern to ensure 
scalability and maintainability. Test execution is managed through the Pytest framework, which provides 
flexibility with fixtures, markers, and parameterization.

Key highlights of this project include:
-End-to-end automation of multiple pages and scenarios within the Heroku app
-Structured and reusable page classes for element interaction
-Automatic screenshot capture on test failures for debugging support
        
## Tech Stack
-Python
-Selenium WebDriver
-Pytest
-Page Object Model (POM)


## Project Structure
Selenium-python-framework/
│── tests/                # Test cases
│── pages/                # Page Object Model classes
│── utils/                # Helpers (driver setup, screenshot utils)
│── reports/              # screenshots
│── conftest.py           # Pytest fixtures
│── requirements.txt      # Dependencies
│── README.md             # Project documentation

## Key Features
-Modular POM design for scalability
-Pytest fixtures for driver setup/teardown
-Automatic screenshots on test failures

## How to Setup & Run
1. Clone the repository
git clone https://github.com/Abishek72002/herokuapp

2. Create & activate virtual environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3. Install Dependencies
pip install -r requirements.txt

Running Tests:-
Run all tests
pytest

Run tests with verbose output
pytest -v

Screenshots on Failure
Screenshots are automatically captured when a test fails.
They are stored in:
reports/screenshots/

## Pages Covered
-Checkbox Page
-Dynamic Elements Page
-Drag and Drop Page
-Alert Page
-Input Page
-Drop Down Page
-Dynamic Controls Page
-Iframe Page
-Entry Ad Page
-Login Page
-Forgot password