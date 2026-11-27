
import pytest
from playwright.sync_api import Page, expect, sync_playwright

BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        test_page = context.new_page()

        yield test_page

        context.close()
        browser.close()


def login(page: Page):
    page.goto(BASE_URL)
    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


# TC01: Valid login
def test_valid_login(page):
    login(page)
    expect(page.locator(".title")).to_have_text("Products")


# TC02: Invalid login
def test_invalid_login(page):
    page.goto(BASE_URL)
    page.locator("#user-name").fill("invalid_user")
    page.locator("#password").fill("wrong_password")
    page.locator("#login-button").click()

    expect(page.locator("[data-test='error']")).to_be_visible()


# TC03: Product listing
def test_product_listing(page):
    login(page)
    expect(page.locator(".inventory_item")).to_have_count(6)


# TC04: Product details
def test_product_details(page):
    login(page)
    page.locator("[data-test='item-4-title-link']").click()

    expect(page.locator(".inventory_details_name")).to_have_text(
        "Sauce Labs Backpack"
    )


# TC05: Add and remove product from cart
def test_add_remove_cart(page):
    login(page)

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    page.locator(
        "[data-test='remove-sauce-labs-backpack']"
    ).click()

    expect(page.locator(".shopping_cart_badge")).to_have_count(0)


# TC06: Product sorting
def test_product_sorting(page):
    login(page)

    page.locator(
        "[data-test='product-sort-container']"
    ).select_option("lohi")

    prices = page.locator(
        ".inventory_item_price"
    ).all_text_contents()

    numeric_prices = [
        float(price.replace("$", ""))
        for price in prices
    ]

    assert numeric_prices == sorted(numeric_prices)


# TC07: Checkout form validation
def test_checkout_validation(page):
    login(page)

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    page.locator(".shopping_cart_link").click()
    page.locator("[data-test='checkout']").click()
    page.locator("[data-test='continue']").click()

    expect(page.locator("[data-test='error']")).to_be_visible()


# TC08: Successful checkout
def test_successful_checkout(page):
    login(page)

    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()

    page.locator(".shopping_cart_link").click()
    page.locator("[data-test='checkout']").click()

    page.locator("[data-test='firstName']").fill("Test")
    page.locator("[data-test='lastName']").fill("User")
    page.locator("[data-test='postalCode']").fill("421301")

    page.locator("[data-test='continue']").click()
    page.locator("[data-test='finish']").click()

    expect(page.locator(".complete-header")).to_have_text(
        "Thank you for your order!"
    )
