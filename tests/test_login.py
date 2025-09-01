import pytest
from playwright.sync_api import expect, Page


@pytest.mark.login
def test_check_redirect_index_login(chromium_page: Page, login_url: str):
    chromium_page.goto('http://localhost:8000/frontend/index.html')
    expect(chromium_page).to_have_url(login_url)
    #page.wait_for_timeout(2000)


@pytest.mark.login
def test_check_navigation_titles(chromium_page_login: Page):
    site_title = chromium_page_login.get_by_test_id('site-title')
    expect(site_title).to_be_visible()
    expect(site_title).to_have_text('Магазин')
    #page.wait_for_timeout(1000)

    login_link = chromium_page_login.get_by_test_id('login-link')
    expect(login_link).to_be_visible()
    expect(login_link).to_have_text('Вход')
    expect(login_link).to_have_attribute("href", "login.html")
    #page.wait_for_timeout(1000)

    register_link = chromium_page_login.get_by_test_id('register-link')
    expect(register_link).to_be_visible()
    expect(register_link).to_have_text('Регистрация')
    expect(register_link).to_have_attribute("href", "register.html")

    #page.wait_for_timeout(1000)


@pytest.mark.login
def test_check_login_form_register_link(chromium_page_login: Page):
    register_link = chromium_page_login.get_by_test_id('register-redirect-link')
    expect(register_link).to_be_visible()
    expect(register_link).to_have_text('Зарегистрируйтесь')
    expect(register_link).to_have_attribute("href", "register.html")

    #page.wait_for_timeout(1000)


@pytest.mark.login
def test_check_login_form(chromium_page_login: Page):
    form_title = chromium_page_login.get_by_test_id('form-title')
    expect(form_title).to_be_visible()
    expect(form_title).to_have_text('Вход в систему')

    email_label = chromium_page_login.get_by_test_id('email-label')
    expect(email_label).to_be_visible()
    expect(email_label).to_have_text('Email:')

    password_label = chromium_page_login.get_by_test_id('password-label')
    expect(password_label).to_be_visible()
    expect(password_label).to_have_text('Пароль:')

    login_button = chromium_page_login.get_by_test_id('login-button')
    expect(login_button).to_be_visible()
    expect(login_button).to_have_text('Войти')

    #page.wait_for_timeout(1000)


@pytest.mark.login
def test_check_login_form_correct_data(chromium_page_login: Page):
    #page.wait_for_timeout(1000)
    email_input = chromium_page_login.get_by_test_id('email-input')
    email_input.fill('aaa@aaa.com')

    #page.wait_for_timeout(1000)
    password_input = chromium_page_login.get_by_test_id('password-input')
    password_input.fill('password')

    login_button = chromium_page_login.get_by_test_id('login-button')
    login_button.click()
    expect(chromium_page_login).to_have_url('http://localhost:8000/frontend/index.html')
    #page.wait_for_timeout(1000)


@pytest.mark.login
def test_check_login_form_incorrect_data(chromium_page_login: Page):
    #page.wait_for_timeout(1000)
    email_input = chromium_page_login.get_by_test_id('email-input')
    email_input.fill('aa@aa.com')

    #page.wait_for_timeout(1000)
    password_input = chromium_page_login.get_by_test_id('password-input')
    password_input.fill('123')

    login_button = chromium_page_login.get_by_test_id('login-button')
    login_button.click()

    error_message = chromium_page_login.get_by_test_id('error-message')
    expect(error_message).to_be_visible()
    expect(error_message).to_have_text('Неверный email или пароль')

    #page.wait_for_timeout(1000)
