# Bug Report

## BUG_001 - Login form submits without validating required fields

**Module:** User Login  
**Severity:** Medium  
**Priority:** High  
**Environment:** Sample Web Login Application  
**Reported By:** Shathvika Kamalanathan  
**Related Test Case:** TC_LOGIN_003  
**Status:** Open

---

## Description

The login form allows submission when both the username and password fields are empty. No required-field validation messages are displayed to the user.

---

## Preconditions

- User is on the login page.

---

## Steps to Reproduce

1. Navigate to the login page.
2. Leave the username field empty.
3. Leave the password field empty.
4. Click the **Login** button.

---

## Expected Result

- Required-field validation messages should be displayed for both fields.
- Form submission should be prevented.
- The user should remain on the login page.

---

## Actual Result

- The form is submitted without displaying validation messages.
- No required-field error message is displayed.

---

## Reproducibility

- Always (as specified in this sample scenario).

---

## Impact

- Users receive no guidance when required login fields are left empty.
- The missing validation may lead to an unsuccessful or incomplete login attempt.

---

## Notes

- Required-field validation should be performed before processing the login submission.
- This is a sample defect report created for portfolio demonstration, not a defect verified against a production application.
