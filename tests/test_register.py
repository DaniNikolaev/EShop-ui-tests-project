import pytest
from playwright.sync_api import expect, Page


@pytest.mark.register
def test_check_navigation_titles(chromium_page_register: Page):
    site_title = chromium_page_register.get_by_test_id('site-title')
    expect(site_title).to_be_visible()
    expect(site_title).to_have_text('Магазин')
    #page.wait_for_timeout(1000)

    login_link = chromium_page_register.get_by_test_id('login-link')
    expect(login_link).to_be_visible()
    expect(login_link).to_have_text('Вход')
    expect(login_link).to_have_attribute("href", "login.html")
    #page.wait_for_timeout(1000)

    register_link = chromium_page_register.get_by_test_id('register-link')
    expect(register_link).to_be_visible()
    expect(register_link).to_have_text('Регистрация')
    expect(register_link).to_have_attribute("href", "register.html")

    #page.wait_for_timeout(1000)


@pytest.mark.register
def test_check_register_form_login_link(chromium_page_register: Page):
    register_link = chromium_page_register.get_by_test_id('login-redirect-link')
    expect(register_link).to_be_visible()
    expect(register_link).to_have_text('Войдите')
    expect(register_link).to_have_attribute("href", "login.html")

    #page.wait_for_timeout(1000)


@pytest.mark.register
def test_check_register_form(chromium_page_register: Page):
    form_title = chromium_page_register.get_by_test_id('form-title')
    expect(form_title).to_be_visible()
    expect(form_title).to_have_text('Регистрация')

    name_label = chromium_page_register.get_by_test_id('name-label')
    expect(name_label).to_be_visible()
    expect(name_label).to_have_text('Имя:')

    email_label = chromium_page_register.get_by_test_id('email-label')
    expect(email_label).to_be_visible()
    expect(email_label).to_have_text('Email:')

    password_label = chromium_page_register.get_by_test_id('password-label')
    expect(password_label).to_be_visible()
    expect(password_label).to_have_text('Пароль:')

    confirm_password_label = chromium_page_register.get_by_test_id('confirm-password-label')
    expect(confirm_password_label).to_be_visible()
    expect(confirm_password_label).to_have_text('Подтвердите пароль:')

    register_button = chromium_page_register.get_by_test_id('register-button')
    expect(register_button).to_be_visible()
    expect(register_button).to_have_text('Зарегистрироваться')

    #page.wait_for_timeout(1000)


@pytest.mark.register
def test_check_register_form_correct_data(chromium_page_register: Page):
    import random as rnd
    #page.wait_for_timeout(1000)
    name_input = chromium_page_register.get_by_test_id('name-input')
    name_input.fill('Джон')

    #page.wait_for_timeout(1000)
    email_input = chromium_page_register.get_by_test_id('email-input')
    email_input.fill(f'aaa@{rnd.randint(1, 1000)}.com')

    #page.wait_for_timeout(1000)
    password_input = chromium_page_register.get_by_test_id('password-input')
    password_input.fill('password')

    #page.wait_for_timeout(1000)
    confirm_password_input = chromium_page_register.get_by_test_id('confirm-password-input')
    confirm_password_input.fill('password')

    register_button = chromium_page_register.get_by_test_id('register-button')
    register_button.click()

    success_message = chromium_page_register.get_by_test_id('success-message')
    expect(success_message).to_be_visible()
    expect(success_message).to_have_text('Регистрация успешна!')

    #page.wait_for_timeout(3000)

    expect(chromium_page_register).to_have_url('http://localhost:8000/frontend/index.html')
    #page.wait_for_timeout(1000)


@pytest.mark.register
def test_check_register_form_existing_email(chromium_page_register: Page):
    #page.wait_for_timeout(1000)
    name_input = chromium_page_register.get_by_test_id('name-input')
    name_input.fill('Джон')

    #page.wait_for_timeout(1000)
    email_input = chromium_page_register.get_by_test_id('email-input')
    email_input.fill(f'aaa@aaa.com')

    #page.wait_for_timeout(1000)
    password_input = chromium_page_register.get_by_test_id('password-input')
    password_input.fill('password')

    #page.wait_for_timeout(1000)
    confirm_password_input = chromium_page_register.get_by_test_id('confirm-password-input')
    confirm_password_input.fill('password')

    register_button = chromium_page_register.get_by_test_id('register-button')
    register_button.click()

    error_message = chromium_page_register.get_by_test_id('error-message')
    expect(error_message).to_be_visible()
    expect(error_message).to_have_text('Пользователь с таким email уже существует')

    #page.wait_for_timeout(1000)


@pytest.mark.register
def test_check_register_form_incorrect_password(chromium_page_register: Page):
    import random as rnd
    #page.wait_for_timeout(1000)
    name_input = chromium_page_register.get_by_test_id('name-input')
    name_input.fill('Джон')

    #page.wait_for_timeout(1000)
    email_input = chromium_page_register.get_by_test_id('email-input')
    email_input.fill(f'aaa@{rnd.randint(1, 1000)}.com')

    #page.wait_for_timeout(1000)
    password_input = chromium_page_register.get_by_test_id('password-input')
    password_input.fill('password')

    #chromium_page_register.wait_for_timeout(1000)
    confirm_password_input = chromium_page_register.get_by_test_id('confirm-password-input')
    confirm_password_input.fill('passworddd')

    register_button = chromium_page_register.get_by_test_id('register-button')
    register_button.click()

    error_message = chromium_page_register.get_by_test_id('error-message')
    expect(error_message).to_be_visible()
    expect(error_message).to_have_text('Пароли не совпадают')

    #page.wait_for_timeout(1000)
