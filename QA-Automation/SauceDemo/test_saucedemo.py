import pytest
from playwright.sync_api import Page, expect


BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


def login(page: Page):
    page.goto(BASE_URL, wait_until="domcontentloaded")

    page.locator('[data-test="username"]').fill(USERNAME)
    page.locator('[data-test="password"]').fill(PASSWORD)
    page.locator('[data-test="login-button"]').click()

    # Verificar acceso al catálogo
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(
        page.locator(".inventory_item").first
    ).to_be_visible()


def test_login_and_product_catalog(page: Page):
    login(page)

    # Verificar los seis productos
    products = page.locator(".inventory_item")

    expect(products).to_have_count(6)

    # Verificar que cada producto tenga nombre y precio
    for product in products.all():
        expect(
            product.locator(".inventory_item_name")
        ).to_be_visible()

        expect(
            product.locator(".inventory_item_price")
        ).to_be_visible()


def test_add_six_products_and_remove_one_from_cart(page: Page):
    login(page)

    # Localizar los botones de agregar al carrito
    add_buttons = page.locator(
        '.inventory_item button[data-test^="add-to-cart"]'
    )

    expect(add_buttons).to_have_count(6)

    # Agregar los seis productos
       for _ in range(6):
            add_buttons.first.click()

    # Verificar cantidad en el carrito
    cart_badge = page.locator(".shopping_cart_badge")
    expect(cart_badge).to_have_text("6")

    # Abrir carrito
    page.locator(".shopping_cart_link").click()

    expect(page).to_have_url(
        "https://www.saucedemo.com/cart.html"
    )

    # Verificar seis productos
    cart_items = page.locator(".cart_item")
    expect(cart_items).to_have_count(6)

    # Eliminar el primer producto
    page.locator(
        '.cart_item button[data-test^="remove"]'
    ).first.click()

    # Verificar que queden cinco productos
    expect(cart_items).to_have_count(5)

    # Verificar cantidad actualizada
    expect(cart_badge).to_have_text("5")
