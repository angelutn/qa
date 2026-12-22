import pytest
from playwright.sync_api import sync_playwright


BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


@pytest.fixture
def page():
    """Create an isolated Chromium page for each test."""
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        browser_page = browser.new_page()
        yield browser_page
        browser.close()


def login(page):
    page.goto(BASE_URL, wait_until="domcontentloaded")
    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()
    page.wait_for_url("**/inventory.html")


def test_login_and_product_catalog(page):
    login(page)

    assert page.locator(".inventory_item").count() == 6
    assert page.locator(".inventory_item_name").count() == 6
    assert page.locator(".inventory_item_price").count() == 6
    assert page.locator(".inventory_item button").count() == 6


def test_add_six_products_and_remove_one_from_cart(page):
    login(page)

    add_buttons = page.locator(".inventory_item button")
    assert add_buttons.count() == 6

    for index in range(add_buttons.count()):
        add_buttons.nth(index).click()

    cart_badge = page.locator(".shopping_cart_badge")
    assert cart_badge.inner_text() == "6"

    page.locator(".shopping_cart_link").click()
    assert page.locator(".cart_item").count() == 6

    backpack = page.locator(".cart_item").filter(
        has_text="Sauce Labs Backpack"
    )
    assert backpack.count() == 1
    backpack.get_by_role("button", name="Remove").click()

    assert cart_badge.inner_text() == "5"
    assert page.locator(".cart_item").count() == 5
