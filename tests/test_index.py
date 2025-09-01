import pytest
from playwright.sync_api import expect, Page


@pytest.mark.index
def test_index_navbar(authenticated_chromium_page: Page):
    site_title = authenticated_chromium_page.get_by_test_id('site-title')
    expect(site_title).to_be_visible()
    expect(site_title).to_have_text('Магазин')

    user_info = authenticated_chromium_page.get_by_test_id('user-info').locator('span')
    expect(user_info).to_be_visible()
    expect(user_info).to_have_text('Добро пожаловать, Тест')

    logout_button = authenticated_chromium_page.get_by_test_id('user-info').locator('button')
    expect(logout_button).to_be_visible()
    expect(logout_button).to_have_text('Выйти')


@pytest.mark.index
def test_catalog_title(authenticated_chromium_page: Page):
    page_title = authenticated_chromium_page.get_by_test_id('page-title')
    expect(page_title).to_be_visible()
    expect(page_title).to_have_text('Каталог товаров')


@pytest.mark.index
def test_catalog_first_product(authenticated_chromium_page: Page):
    product_image_1 = authenticated_chromium_page.get_by_test_id('product-image-1')
    expect(product_image_1).to_be_visible()
    expect(product_image_1).to_have_text('Ноутбук игровой')

    product_title_1 = authenticated_chromium_page.get_by_test_id('product-title-1')
    expect(product_title_1).to_be_visible()
    expect(product_title_1).to_have_text('Ноутбук игровой')

    product_price_1 = authenticated_chromium_page.get_by_test_id('product-price-1')
    expect(product_price_1).to_be_visible()
    expect(product_price_1).to_have_text('89 999,00 ₽')

    product_category_1 = authenticated_chromium_page.get_by_test_id('product-category-1')
    expect(product_category_1).to_be_visible()
    expect(product_category_1).to_have_text('Электроника')

    product_description_1 = authenticated_chromium_page.get_by_test_id('product-description-1')
    expect(product_description_1).to_be_visible()
    expect(product_description_1).to_have_text('Мощный игровой ноутбук с процессором Intel Core i7 и видеокартой RTX 4060')

    button_add_to_cart_1 = authenticated_chromium_page.get_by_test_id('add-to-cart-1')
    expect(button_add_to_cart_1).to_be_visible()
    expect(button_add_to_cart_1).to_have_text('🛒 В корзину')
