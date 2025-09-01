from playwright.sync_api import sync_playwright, expect


def check_redirect_index_login():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/index.html')
        expect(page).to_have_url('http://localhost:8000/login.html')
        page.wait_for_timeout(2000)


def check_navigation_titles():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/login.html')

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


def check_login_form_register_link():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/login.html')

        register_link = page.get_by_test_id('register-redirect-link')
        expect(register_link).to_be_visible()
        expect(register_link).to_have_text('Зарегистрируйтесь')
        expect(register_link).to_have_attribute("href", "register.html")

        page.wait_for_timeout(1000)


def check_login_form():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/login.html')

        form_title = page.get_by_test_id('form-title')
        expect(form_title).to_be_visible()
        expect(form_title).to_have_text('Вход в систему')

        email_label = page.get_by_test_id('email-label')
        expect(email_label).to_be_visible()
        expect(email_label).to_have_text('Email:')

        password_label = page.get_by_test_id('password-label')
        expect(password_label).to_be_visible()
        expect(password_label).to_have_text('Пароль:')

        login_button = page.get_by_test_id('login-button')
        expect(login_button).to_be_visible()
        expect(login_button).to_have_text('Войти')

        page.wait_for_timeout(1000)


def check_login_form_correct_data():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/login.html')

        page.wait_for_timeout(1000)
        email_input = page.get_by_test_id('email-input')
        email_input.fill('aaa@aaa.com')

        page.wait_for_timeout(1000)
        password_input = page.get_by_test_id('password-input')
        password_input.fill('password')

        login_button = page.get_by_test_id('login-button')
        login_button.click()
        expect(page).to_have_url('http://localhost:8000/index.html')
        page.wait_for_timeout(1000)


def check_login_form_incorrect_data():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://localhost:8000/login.html')

        page.wait_for_timeout(1000)
        email_input = page.get_by_test_id('email-input')
        email_input.fill('aa@aa.com')

        page.wait_for_timeout(1000)
        password_input = page.get_by_test_id('password-input')
        password_input.fill('123')

        login_button = page.get_by_test_id('login-button')
        login_button.click()

        error_message = page.get_by_test_id('error-message')
        expect(error_message).to_be_visible()
        expect(error_message).to_have_text('Неверный email или пароль')

        page.wait_for_timeout(1000)


check_login_form_incorrect_data()