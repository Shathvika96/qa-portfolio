
# Import Selenium WebDriver to control the Chrome browser
from selenium import webdriver

# Import By to locate webpage elements
from selenium.webdriver.common.by import By

# Import WebDriverWait to wait for elements to load
from selenium.webdriver.support.ui import WebDriverWait

# Import expected conditions for explicit waits
from selenium.webdriver.support import expected_conditions as EC


# Test case: Verify that a user can add a product to the shopping cart
def test_add_product_to_cart():

    # Launch a new Chrome browser session
    driver = webdriver.Chrome()

    try:
        # STEP 1: Open the SauceDemo website
        driver.get("https://www.saucedemo.com/")

        # STEP 2: Locate the username field and enter the username
        driver.find_element(By.ID, "user-name").send_keys("standard_user")

        # Locate the password field and enter the password
        driver.find_element(By.ID, "password").send_keys("secret_sauce")

        # Locate and click the Login button
        driver.find_element(By.ID, "login-button").click()

        # STEP 3: Wait until the product listing becomes visible
        # Maximum wait time is 10 seconds
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_item")
            )
        )

        # STEP 4: Locate the Add to Cart button for the Backpack
        # Click the button to add the product to the cart
        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()

        # STEP 5: Wait until the shopping cart badge appears
        cart_badge = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "shopping_cart_badge")
            )
        )

        # Verify that the cart badge displays 1
        # This confirms that one product was added
        assert cart_badge.text == "1"

        # STEP 6: Locate and click the shopping cart icon
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        # STEP 7: Wait until the product name appears in the cart
        cart_product = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_item_name")
            )
        )

        # Verify that the correct product is displayed in the cart
        assert cart_product.text == "Sauce Labs Backpack"

    finally:
        # STEP 8: Close the browser, even if the test fails
        driver.quit()
