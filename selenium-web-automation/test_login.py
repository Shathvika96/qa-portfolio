
# Import Selenium WebDriver to control the Chrome browser
from selenium import webdriver

# Import By to locate webpage elements
from selenium.webdriver.common.by import By

# Import WebDriverWait to implement explicit waits
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions for wait conditions
from selenium.webdriver.support import expected_conditions as EC


# Test case: Verify successful login
def test_login_successful():

    # Launch Chrome browser
    driver = webdriver.Chrome()

    try:
        # STEP 1: Navigate to SauceDemo login page
        driver.get("https://www.saucedemo.com/")

        # STEP 2: Locate username field and enter valid username
        driver.find_element(By.ID, "user-name").send_keys("standard_user")

        # Locate password field and enter valid password
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        # Locate and click Login button
        driver.find_element(By.ID, "login-button").click()

        # STEP 3: Wait until the Products page heading is visible
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )

        # STEP 4: Verify that the browser navigated to the inventory page
        assert driver.current_url.endswith("/inventory.html")

        # STEP 5: Verify that the page heading displays Products
        page_title = driver.find_element(By.CLASS_NAME, "title")
        assert page_title.text == "Products"

    finally:
        # STEP 6: Close the browser even if the test fails
        driver.quit()
