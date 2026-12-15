from selenium.webdriver.common.by import By


class LoginPageLocators:
    #локаторы авторизации
    ID_USERNAME = (By.ID, 'user-name')
    ID_PASSWORD = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    PAGE_LABS = (By.CSS_SELECTOR, '#root > div > div.login_logo')
    SWAG_LABS_AUTH = (By.CSS_SELECTOR, '#header_container > div.primary_header > div.header_label > div')


