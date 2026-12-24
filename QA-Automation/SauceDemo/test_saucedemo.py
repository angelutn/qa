from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def login(page: Page) -> None:
    page.goto(BASE_URL, wait_until="domcontentloaded")
    page.locator("#user-name").fill(USERNAME)
    page.locator("#password").fill(PASSWORD)
    page.locator("#login-button").click()
    page.wait_for_url("**/inventory.html")


def test_login_and_product_catalog(page: Page) -> None:
    login(page)

    expect(page.locator(".inventory_item")).to_have_count(6)
    expect(page.locator(".inventory_item_name")).to_have_count(6)
    expect(page.locator(".inventory_item_price")).to_have_count(6)
    expect(page.get_by_role("button", name="Add to cart")).to_have_count(6)


def test_add_six_products_and_remove_one_from_cart(page: Page) -> None:
    login(page)

    add_buttons = page.get_by_role("button", name="Add to cart")
    expect(add_buttons).to_have_count(6)

    total_items = add_buttons.count()
    for _ in range(total_items):
        page.get_by_role("button", name="Add to cart").first.click()

    cart_badge = page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("6")

    page.locator(".shopping_cart_link").click()
    page.wait_for_url("**/cart.html")

    cart_items = page.locator(".cart_item")
    expect(cart_items).to_have_count(6)

    backpack = cart_items.filter(has_text="Sauce Labs Backpack")
    expect(backpack).to_have_count(1)
    backpack.get_by_role("button", name="Remove").click()

    expect(cart_badge).to_have_text("5")
    expect(cart_items).to_have_count(5)
