# Test Cases

## Module: User Login

**Test Type:** Functional Testing  
**Application:** Sample Login Application

---

### TC_LOGIN_001 - Verify login with valid credentials

**Preconditions:**
- User account is registered and active.
- User is on the login page.

**Test Data:**
- Username: valid_user
- Password: valid_password

**Steps:**
1. Navigate to the login page.
2. Enter a valid username.
3. Enter a valid password.
4. Click the Login button.

**Expected Result:**
- User is successfully logged in.
- User is redirected to the dashboard.

**Actual Result:**
- User successfully logged in and redirected to the dashboard.

**Status:** Pass

---

### TC_LOGIN_002 - Verify login with invalid password

**Preconditions:**
- User account is registered and active.
- User is on the login page.

**Test Data:**
- Username: valid_user
- Password: invalid_password

**Steps:**
1. Navigate to the login page.
2. Enter a valid username.
3. Enter an invalid password.
4. Click the Login button.

**Expected Result:**
- An appropriate error message is displayed.
- User is not logged in.

**Actual Result:**
- Error message "Invalid credentials" displayed.
- User was not logged in.

**Status:** Pass

---

### TC_LOGIN_003 - Verify login with empty required fields

**Preconditions:**
- User is on the login page.

**Test Data:**
- Username: blank
- Password: blank

**Steps:**
1. Navigate to the login page.
2. Leave the username and password fields empty.
3. Click the Login button.

**Expected Result:**
- Validation messages are displayed for both required fields.
- Form submission is prevented.
- User is not logged in.

**Actual Result:**
- Form was submitted without displaying validation messages.

**Status:** Fail

**Related Defect:** BUG_001

---

### TC_LOGIN_004 - Verify login with invalid username

**Preconditions:**
- User account does not exist.
- User is on the login page.

**Test Data:**
- Username: invalid_user
- Password: valid_password

**Steps:**
1. Navigate to the login page.
2. Enter an invalid username.
3. Enter a valid password.
4. Click the Login button.

**Expected Result:**
- An appropriate error message is displayed.
- User is not logged in.

**Actual Result:**
- Error message "Invalid username" displayed.
- User was not logged in.

**Status:** Pass

---

### TC_LOGIN_005 - Verify validation when username is empty

**Preconditions:**
- User is on the login page.

**Test Data:**
- Username: blank
- Password: valid_password

**Steps:**
1. Navigate to the login page.
2. Leave the username field empty.
3. Enter a valid password.
4. Click the Login button.

**Expected Result:**
- A required-field validation message is displayed for the username.
- Form submission is prevented.
- User is not logged in.

**Actual Result:** Not Executed

**Status:** Not Executed

---

### TC_LOGIN_006 - Verify validation when password is empty

**Preconditions:**
- User is on the login page.

**Test Data:**
- Username: valid_user
- Password: blank

**Steps:**
1. Navigate to the login page.
2. Enter a valid username.
3. Leave the password field empty.
4. Click the Login button.

**Expected Result:**
- A required-field validation message is displayed for the password.
- Form submission is prevented.
- User is not logged in.

**Actual Result:** Not Executed

**Status:** Not Executed

---

## Test Execution Summary

| Metric | Count |
|---|---:|
| Total Test Cases | 6 |
| Passed | 3 |
| Failed | 1 |
| Not Executed | 2 |

**Note:** These are illustrative sample test scenarios and execution results for portfolio demonstration, not results from a verified production application. The Not Executed cases have not been tested.
