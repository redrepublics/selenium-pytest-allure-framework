import pytest
import allure
from auth_data import AuthData
from base_page import BasePage
from login_page_locators import LoginPageLocators

@allure.epic('Проверка страницы интернет-магазина')
@pytest.mark.regression
class TestSuccess:
    @pytest.mark.authorization
    @allure.feature('Проверка корректной авторизации на сайте')
    @allure.story('Ввод конкретного логина и пароля','TASK001')
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.regression
    def test_successful_login(self, driver):
        with allure.step('Заходим на страницу'):
            page_auth = BasePage(driver)
            page_auth.open(AuthData.base_url)
            assert  page_auth.with_page_load(LoginPageLocators.PAGE_LABS), 'Не смогли зайти на страницу'
        with allure.step('Вводим данные и авторизауемся на сайте'):
            user_field = page_auth.find_element(LoginPageLocators.ID_USERNAME)
            user_field.send_keys(AuthData.accepted_user)
            password_field = page_auth.find_element(LoginPageLocators.ID_PASSWORD)
            password_field.send_keys(AuthData.accepted_password)
            button_filed = page_auth.find_element(LoginPageLocators.LOGIN_BUTTON)
            button_filed.click()
        with allure.step('Проверяем что прошли страницу авторизации'):
            assert page_auth.with_page_load(LoginPageLocators.SWAG_LABS_AUTH), 'Не могли авторизоваться'

    @pytest.mark.parametrize(
        "username, password",
        [
            ("visual_user", AuthData.accepted_password),
            ("problem_user", AuthData.accepted_password),
            ("performance_glitch_user", AuthData.accepted_password),
        ]
    )
    @allure.feature('Проверка корректной авторизации на сайте')
    @allure.story('Ввод правильной информации', 'TASK002')
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.regression
    @pytest.mark.smoke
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

    @allure.feature('Глобальная проверка покупки в корзине')
    @allure.story('UX сценарий покупки', 'TASK003')
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.e2e
    @pytest.mark.regression
    def test_add_and_verify_product_in_cart(self, driver):
        page_auth = BasePage(driver)
        page_auth.open(AuthData.base_url)
        user_field = page_auth.find_element(LoginPageLocators.ID_USERNAME)
        user_field.send_keys(AuthData.accepted_user)
        password_field = page_auth.find_element(LoginPageLocators.ID_PASSWORD)
        password_field.send_keys(AuthData.accepted_password)
        button_filed = page_auth.find_element(LoginPageLocators.LOGIN_BUTTON)
        button_filed.click()
        add_to_cart_filed = page_auth.find_element(LoginPageLocators.ADD_TO_CART_BUTTON)
        add_to_cart_filed.click()
        cart_icon = page_auth.find_element(LoginPageLocators.CART_SHOPPING_ICON)
        cart_icon.click()
        result_sauce_labs = page_auth.find_element(LoginPageLocators.CART_PRODUCT_NAME).text
        result_cart_cont = page_auth.find_element(LoginPageLocators.CART_PRODUCT_PRICE).text
        assert result_cart_cont == AuthData.cart_cont
        assert result_sauce_labs == AuthData.sauce_lab_text

    @pytest.mark.regression
    @pytest.mark.xfail
    def test_successful_login_xfail(self, driver):
        with allure.step('Заходим на страницу'):
            page_auth = BasePage(driver)
            page_auth.open(AuthData.base_url)
            assert page_auth.with_page_load(LoginPageLocators.PAGE_LABS), 'Не смогли зайти на страницу'
        with allure.step('Вводим данные и авторизауемся на сайте'):
            user_field = page_auth.find_element(LoginPageLocators.ID_USERNAME)
            user_field.send_keys(AuthData.accepted_user)
            password_field = page_auth.find_element(LoginPageLocators.ID_PASSWORD)
            password_field.send_keys(AuthData.accepted_password)
            button_filed = page_auth.find_element(LoginPageLocators.LOGIN_BUTTON)
            button_filed.click()
        with allure.step('Проверяем что прошли страницу авторизации'):
            assert page_auth.with_page_load(LoginPageLocators.SWAG_LABS_AUTH), 'Не могли авторизоваться'
            assert page_auth == 6

    @pytest.mark.skip(reason="Специально пропускаем")
    def test_successful_login_skip(self, driver):
        with allure.step('Проверяем'):
            page_auth = BasePage(driver)
            page_auth.open(AuthData.base_url)
            assert page_auth == 6




