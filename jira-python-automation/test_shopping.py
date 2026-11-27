
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


@pytest.fixture
def driver():
    # Start Chrome browser
    browser = webdriver.Chrome()
    browser.maximize_window()

    yield browser

    # Close browser after test
    browser.quit()


def login(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "user-name").send_keys(USERNAME)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()


def test_valid_login(driver):
    login(driver)

    # Verify successful login
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )

    assert "inventory" in driver.current_url


def test_invalid_login(driver):
    driver.get(BASE_URL)

    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    error_message = driver.find_element(
        By.CLASS_NAME, "error-message-container"
    ).text

    assert "Username and password do not match" in error_message


def test_add_product_to_cart(driver):
    login(driver)

    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    ).click()

    cart_badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    ).text

    assert cart_badge == "1"

'''
def test_remove_product_from_cart(driver):
    login(driver)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    ).click()

    cart_items = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    assert len(cart_items) == 0
'''

def test_remove_product_from_cart(driver):
    login(driver)

    # Add product to cart
    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    # Open shopping cart
    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    # Wait until cart page is loaded
    WebDriverWait(driver, 10).until(
        EC.url_contains("cart.html")
    )

    # Wait until product is visible in cart
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_item")
        )
    )

    # Locate Remove button again and wait until clickable
    remove_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.ID, "remove-sauce-labs-backpack")
        )
    )

    remove_button.click()

    # Wait until product is removed
    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located(
            (By.CLASS_NAME, "cart_item")
        )
    )

    # Verify cart is empty
    cart_items = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    assert len(cart_items) == 0
