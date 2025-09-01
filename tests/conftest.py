import pytest
from playwright.sync_api import sync_playwright, Page


@pytest.fixture(scope='session')
def register_url() -> str:
    return 'http://localhost:8000/frontend/register.html'


@pytest.fixture(scope='session')
def login_url() -> str:
    return 'http://localhost:8000/frontend/login.html'


@pytest.fixture(scope='session')
def index_url() -> str:
    return 'http://localhost:8000/frontend/index.html'


@pytest.fixture()
def chromium_page() -> Page:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()


@pytest.fixture
def authenticated_chromium_page(chromium_page_login: Page, index_url: str):
    chromium_page_login.evaluate("""
        // Очищаем старые данные
        localStorage.clear();

        // Создаем тестового пользователя
        const testUser = {
            id: 1,
            email: 'test@test.com',
            password: 'password',
            name: 'Тест'
        };

        // Сохраняем в registeredUsers
        localStorage.setItem('registeredUsers', JSON.stringify([testUser]));

        // Устанавливаем текущего пользователя (без пароля)
        const { password, ...userWithoutPassword } = testUser;
        localStorage.setItem('currentUser', JSON.stringify(userWithoutPassword));
    """)

    chromium_page_login.goto(index_url)
    yield chromium_page_login
    chromium_page_login.evaluate("localStorage.clear()")


@pytest.fixture()
def chromium_page_register(chromium_page: Page, register_url: str) -> Page:
    chromium_page.goto(register_url)
    yield chromium_page


@pytest.fixture()
def chromium_page_login(chromium_page: Page, login_url: str) -> Page:
    chromium_page.goto(login_url)
    yield chromium_page
