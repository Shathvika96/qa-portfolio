
# Import Selenium WebDriver to control the Chrome browser
from selenium import webdriver

# Import By to locate webpage elements
from selenium.webdriver.common.by import By

# Import WebDriverWait for explicit waits
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions
from selenium.webdriver.support import expected_conditions as EC


# Test case: Verify products are displayed after login
def test_products_are_displayed():

    # Launch Chrome browser
    driver = webdriver.Chrome()

    try:
        # STEP 1: Open SauceDemo website
        driver.get("https://www.saucedemo.com/")

        # STEP 2: Enter valid login credentials
        driver.find_element(By.ID, "user-name").send_keys("standard_user")
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        # Click Login button
        driver.find_element(By.ID, "login-button").click()

        # STEP 3: Wait until at least one product container is visible
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_item")
            )
        )

        # STEP 4: Find all product containers on the page
        products = driver.find_elements(By.CLASS_NAME, "inventory_item")

        # STEP 5: Verify that at least one product is displayed
        assert len(products) > 0

    finally:
        # STEP 6: Close browser
        driver.quit()
