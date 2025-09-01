from playwright.sync_api import sync_playwright, expect


def check_navigation_titles():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/register.html')

        site_title = page.get_by_test_id('site-title')
        expect(site_title).to_be_visible()
        expect(site_title).to_have_text('Магазин')
        page.wait_for_timeout(1000)

        login_link = page.get_by_test_id('login-link')
        expect(login_link).to_be_visible()
        expect(login_link).to_have_text('Вход')
        expect(login_link).to_have_attribute("href", "login.html")
        page.wait_for_timeout(1000)

        register_link = page.get_by_test_id('register-link')
        expect(register_link).to_be_visible()
        expect(register_link).to_have_text('Регистрация')
        expect(register_link).to_have_attribute("href", "register.html")

        page.wait_for_timeout(1000)


def check_register_form_login_link():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/register.html')

        register_link = page.get_by_test_id('login-redirect-link')
        expect(register_link).to_be_visible()
        expect(register_link).to_have_text('Войдите')
        expect(register_link).to_have_attribute("href", "login.html")

        page.wait_for_timeout(1000)


def check_register_form():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/register.html')

        form_title = page.get_by_test_id('form-title')
        expect(form_title).to_be_visible()
        expect(form_title).to_have_text('Регистрация')

        name_label = page.get_by_test_id('name-label')
        expect(name_label).to_be_visible()
        expect(name_label).to_have_text('Имя:')

        email_label = page.get_by_test_id('email-label')
        expect(email_label).to_be_visible()
        expect(email_label).to_have_text('Email:')

        password_label = page.get_by_test_id('password-label')
        expect(password_label).to_be_visible()
        expect(password_label).to_have_text('Пароль:')

        confirm_password_label = page.get_by_test_id('confirm-password-label')
        expect(confirm_password_label).to_be_visible()
        expect(confirm_password_label).to_have_text('Подтвердите пароль:')

        register_button = page.get_by_test_id('register-button')
        expect(register_button).to_be_visible()
        expect(register_button).to_have_text('Зарегистрироваться')

        page.wait_for_timeout(1000)


def check_register_form_correct_data():
    import random as rnd
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/register.html')

        page.wait_for_timeout(1000)
        name_input = page.get_by_test_id('name-input')
        name_input.fill('Джон')

        page.wait_for_timeout(1000)
        email_input = page.get_by_test_id('email-input')
        email_input.fill(f'aaa@{rnd.randint(1, 1000)}.com')

        page.wait_for_timeout(1000)
        password_input = page.get_by_test_id('password-input')
        password_input.fill('password')

        page.wait_for_timeout(1000)
        confirm_password_input = page.get_by_test_id('confirm-password-input')
        confirm_password_input.fill('password')

        register_button = page.get_by_test_id('register-button')
        register_button.click()

        success_message = page.get_by_test_id('success-message')
        expect(success_message).to_be_visible()
        expect(success_message).to_have_text('Регистрация успешна!')

        page.wait_for_timeout(3000)

        expect(page).to_have_url('http://localhost:8000/index.html')
        page.wait_for_timeout(1000)


def check_register_form_existing_email():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/register.html')

        page.wait_for_timeout(1000)
        name_input = page.get_by_test_id('name-input')
        name_input.fill('Джон')

        page.wait_for_timeout(1000)
        email_input = page.get_by_test_id('email-input')
        email_input.fill(f'aaa@aaa.com')

        page.wait_for_timeout(1000)
        password_input = page.get_by_test_id('password-input')
        password_input.fill('password')

        page.wait_for_timeout(1000)
        confirm_password_input = page.get_by_test_id('confirm-password-input')
        confirm_password_input.fill('password')

        register_button = page.get_by_test_id('register-button')
        register_button.click()

        error_message = page.get_by_test_id('error-message')
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text('Пользователь с таким email уже существует')

        page.wait_for_timeout(1000)


def check_register_form_incorrect_password():
    import random as rnd
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/register.html')

        page.wait_for_timeout(1000)
        name_input = page.get_by_test_id('name-input')
        name_input.fill('Джон')

        page.wait_for_timeout(1000)
        email_input = page.get_by_test_id('email-input')
        email_input.fill(f'aaa@{rnd.randint(1, 1000)}.com')

        page.wait_for_timeout(1000)
        password_input = page.get_by_test_id('password-input')
        password_input.fill('password')

        page.wait_for_timeout(1000)
        confirm_password_input = page.get_by_test_id('confirm-password-input')
        confirm_password_input.fill('passworddd')

        register_button = page.get_by_test_id('register-button')
        register_button.click()

        error_message = page.get_by_test_id('error-message')
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text('Пароли не совпадают')

        page.wait_for_timeout(1000)

