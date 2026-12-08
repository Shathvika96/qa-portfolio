# Selenium E-commerce UI Automation Project

## Project Overview

This project demonstrates web UI automation testing using Python, Selenium WebDriver, and pytest.

The tests are performed on the SauceDemo practice e-commerce website.

The main objective is to automate common user workflows, including login, product verification, and shopping cart functionality.

## Technologies Used

- Python
- Selenium WebDriver
- pytest
- Google Chrome
- Visual Studio Code

## Automated Test Scenarios

| Test File | Test Scenario | Expected Result |
|---|---|---|
| `test_login.py` | Verify successful login | User navigates to the Products page |
| `test_products.py` | Verify products are displayed | Product listings are visible |
| `test_cart.py` | Add a product to the shopping cart | Selected product appears in the cart |

## Project Structure

```text
QA_Tests/
│
├── test_login.py
├── test_products.py
├── test_cart.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Test Environment

**Application:** SauceDemo  
**Website:** https://www.saucedemo.com/  
**Test Account:** standard_user

The practice account credentials are used for automated testing.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd QA_Tests
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run all automated tests

```bash
python -m pytest -v
```

### 5. Run an individual test

```bash
python -m pytest test_login.py -v
```

## Testing Concepts Demonstrated

- Selenium WebDriver browser automation
- Element identification using ID and class name locators
- User interactions using `send_keys()` and `click()`
- Explicit waits using `WebDriverWait`
- Assertions for expected results
- Finding single and multiple web elements
- pytest test discovery and execution
- Browser cleanup using `try` and `finally`

## Test Results

The project currently contains three automated UI test cases.

All three tests have passed individually.

Full-suite execution should be performed before publishing the final test results.

- All Tests Passed
- Successful Login
- Products Displayed
- Shopping Cart Verification

## Future Improvements

- Add negative login test scenarios
- Implement reusable login setup
- Add product sorting tests
- Add product removal from cart tests
- Generate automated HTML test reports
- Improve test organization using pytest fixtures

## Author

Software QA Testing Portfolio Project
