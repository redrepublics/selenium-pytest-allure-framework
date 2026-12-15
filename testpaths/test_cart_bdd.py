import allure
from pytest_bdd import scenario, given, when, then

from base_page import BasePage
from auth_data import AuthData
from login_page_locators import LoginPageLocators


@scenario("../features/cart.feature", "Добавление товара в корзину")
@allure.title("BDD: Add Sauce Labs Backpack to cart")
def test_add_product_to_cart():
    pass


@given("пользователь авторизован")
@allure.step("Login with valid credentials")
def user_is_logged_in(driver):
    page = BasePage(driver)
    page.open(AuthData.base_url)
    page.find_element(LoginPageLocators.ID_USERNAME).send_keys(AuthData.accepted_user)
    page.find_element(LoginPageLocators.ID_PASSWORD).send_keys(AuthData.accepted_password)
    page.find_element(LoginPageLocators.LOGIN_BUTTON).click()


@when("пользователь добавляет Sauce Labs Backpack в корзину")
@allure.step("Add Sauce Labs Backpack to cart")
def add_product(driver):
    page = BasePage(driver)
    page.find_element(LoginPageLocators.ADD_TO_CART_BUTTON).click()


@when("пользователь открывает корзину покупок")
@allure.step("Open shopping cart")
def open_cart(driver):
    page = BasePage(driver)
    page.find_element(LoginPageLocators.CART_SHOPPING_ICON).click()


@then("Sauce Labs Backpack отображается в корзине")
@allure.step("Verify product in cart")
def verify_product_in_cart(driver):
    page = BasePage(driver)
    product_name = page.find_element(LoginPageLocators.CART_PRODUCT_NAME).text
    assert product_name == AuthData.sauce_lab_text