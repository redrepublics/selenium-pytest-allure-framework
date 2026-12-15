import pytest
from auth_data import AuthData
from base_page import BasePage
from login_page_locators import LoginPageLocators
import time

class TestSuccess:
    @pytest.mark.authorization
    def test_successful_login(self, driver):
        page_auth = BasePage(driver)
        page_auth.open(AuthData.base_url)
        assert  page_auth.with_page_load(LoginPageLocators.PAGE_LABS), 'Не смогли зайти на страницу'
        user_field = page_auth.find_element(LoginPageLocators.ID_USERNAME)
        user_field.send_keys(AuthData.accepted_user)
        password_field = page_auth.find_element(LoginPageLocators.ID_PASSWORD)
        password_field.send_keys(AuthData.accepted_password)
        button_filed = page_auth.find_element(LoginPageLocators.LOGIN_BUTTON)
        button_filed.click()
        assert page_auth.with_page_load(LoginPageLocators.SWAG_LABS_AUTH), 'Не могли авторизоваться'

    @pytest.mark.parametrize(
        "username, password",
        [
            ("visual_user", AuthData.accepted_password),
            ("problem_user", AuthData.accepted_password),
            ("performance_glitch_user", AuthData.accepted_password),
        ]
    )
    def test_successful_login_all_pages(self, driver, username, password):
        page_auth = BasePage(driver)
        page_auth.open(AuthData.base_url)
        user_field = page_auth.find_element(LoginPageLocators.ID_USERNAME)
        user_field.send_keys(username)
        password_field = page_auth.find_element(LoginPageLocators.ID_PASSWORD)
        password_field.send_keys(password)
        button_filed = page_auth.find_element(LoginPageLocators.LOGIN_BUTTON)
        button_filed.click()
        assert page_auth.with_page_load(LoginPageLocators.SWAG_LABS_AUTH), 'Не могли авторизоваться'



