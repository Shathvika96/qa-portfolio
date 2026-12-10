# Regression Test Scope

## Module: User Login

## Objective

This document defines the login functionality and test scenarios to be included in regression testing after application changes. The objective is to ensure that existing login functionality continues to work as expected.

## Scope

The following scenarios are included in the regression testing scope:

| Test Scenario | Description |
|---|---|
| Valid Login | Verify that users can log in using valid credentials. |
| Invalid Password | Verify that login is rejected when an incorrect password is entered. |
| Invalid Username | Verify that login is rejected when an unregistered username is entered. |
| Empty Username and Password | Verify that required-field validation appears when both fields are empty. |
| Empty Username | Verify that validation appears when the username field is empty. |
| Empty Password | Verify that validation appears when the password field is empty. |
| Error Message Verification | Verify that appropriate error or validation messages are displayed. |

## Regression Testing Approach

- Re-execute relevant login test cases after changes to the login functionality.
- Verify that previously working login scenarios continue to behave as expected.
- Check that validation messages are displayed correctly.
- Confirm that unsuccessful login attempts do not allow access to the application.
- Report and track any newly identified defects.

## Entry Criteria

- A change has been made to the login functionality or related validation.
- The updated application is available for testing.
- Relevant test cases are documented.

## Exit Criteria

- All planned regression test cases have been executed.
- Test results have been documented.
- Identified defects have been reported.

## Notes

This document represents a sample regression testing scope for a login application. It is intended for QA portfolio demonstration and does not represent testing performed on a production application.
