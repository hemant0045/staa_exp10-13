
import pytest
from playwright.sync_api import sync_playwright, expect


# --------------------------------------------------
# Application Configuration
# --------------------------------------------------

BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


# --------------------------------------------------
# Browser Fixture
# --------------------------------------------------

@pytest.fixture
def page():
    """
    Launch Google Chrome and create a new page
    for each test case.
    """

    with sync_playwright() as playwright:

        browser = playwright.chromium.launch(
            channel="chrome",
            headless=True
        )

        browser_context = browser.new_context()
        test_page = browser_context.new_page()

        yield test_page

        browser_context.close()
        browser.close()


# --------------------------------------------------
# Login Function
# --------------------------------------------------

def login(page):
    """
    Login to SauceDemo using valid credentials.
    """

    page.goto(BASE_URL)

    page.get_by_placeholder("Username").fill(USERNAME)
    page.get_by_placeholder("Password").fill(PASSWORD)

    page.get_by_role(
        "button",
        name="Login"
    ).click()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


# --------------------------------------------------
# TC-01: Valid Login
# --------------------------------------------------

def test_valid_login(page):
    """
    Verify login with valid credentials.
    """

    login(page)

    expect(
        page.locator(".title")
    ).to_have_text("Products")


# --------------------------------------------------
# TC-02: Invalid Login
# --------------------------------------------------

def test_invalid_login(page):
    """
    Verify login with invalid credentials.
    """

    page.goto(BASE_URL)

    page.get_by_placeholder("Username").fill("invalid_user")
    page.get_by_placeholder("Password").fill("wrong_password")

    page.get_by_role(
        "button",
        name="Login"
    ).click()

    expect(
        page.locator("[data-test='error']")
    ).to_be_visible()


# --------------------------------------------------
# TC-03: Add Product to Cart
# --------------------------------------------------

def test_add_product_to_cart(page):
    """
    Verify that a product can be added to the cart.
    """

    login(page)

    product = page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role(
        "button",
        name="Add to cart"
    ).click()

    expect(
        page.locator(".shopping_cart_badge")
    ).to_have_text("1")


# --------------------------------------------------
# TC-04: Verify Product in Cart
# --------------------------------------------------

def test_cart_contains_selected_product(page):
    """
    Verify that the selected product is displayed
    in the shopping cart.
    """

    login(page)

    product = page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role(
        "button",
        name="Add to cart"
    ).click()

    page.locator(".shopping_cart_link").click()

    cart_product = page.locator(".cart_item").filter(
        has_text="Sauce Labs Backpack"
    )

    expect(cart_product).to_be_visible()

    expect(
        cart_product.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Backpack")


# --------------------------------------------------
# TC-05, TC-06, TC-07: Complete Checkout
# --------------------------------------------------

def test_complete_checkout(page):
    """
    Verify product selection, customer information,
    checkout summary, and order confirmation.
    """

    login(page)

    # Add product to cart
    product = page.locator(".inventory_item").filter(
        has_text="Sauce Labs Backpack"
    )

    product.get_by_role(
        "button",
        name="Add to cart"
    ).click()

    # Open shopping cart
    page.locator(".shopping_cart_link").click()

    # Verify selected product
    cart_product = page.locator(".cart_item").filter(
        has_text="Sauce Labs Backpack"
    )

    expect(cart_product).to_be_visible()

    expect(
        cart_product.locator(".inventory_item_name")
    ).to_have_text("Sauce Labs Backpack")

    # Start checkout
    page.get_by_role(
        "button",
        name="Checkout"
    ).click()

    # Enter customer information
    page.locator("[data-test='firstName']").fill("Test")
    page.locator("[data-test='lastName']").fill("Customer")
    page.locator("[data-test='postalCode']").fill("421301")

    # Continue to order summary
    page.get_by_role(
        "button",
        name="Continue"
    ).click()

    # Verify checkout summary
    expect(
        page.locator(".summary_info")
    ).to_be_visible()

    # Finish checkout
    page.get_by_role(
        "button",
        name="Finish"
    ).click()

    # Verify order confirmation
    expect(
        page.locator(".complete-header")
    ).to_have_text("Thank you for your order!")


# --------------------------------------------------
# TC-08: Logout
# --------------------------------------------------

def test_logout(page):
    """
    Verify that the user can logout successfully.
    """

    login(page)

    # Open side menu
    page.locator("#react-burger-menu-btn").click()

    # Click Logout
    logout_link = page.locator("#logout_sidebar_link")

    expect(logout_link).to_be_visible()

    logout_link.click()

    # Verify redirect to login page
    expect(page).to_have_url(BASE_URL)
