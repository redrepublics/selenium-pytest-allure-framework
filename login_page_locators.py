from selenium.webdriver.common.by import By


class LoginPageLocators:
    #локаторы авторизации
    ID_USERNAME = (By.ID, 'user-name')
    ID_PASSWORD = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    PAGE_LABS = (By.CSS_SELECTOR, '#root > div > div.login_logo')
    SWAG_LABS_AUTH = (By.CSS_SELECTOR, '#header_container > div.primary_header > div.header_label > div')
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, '#add-to-cart-sauce-labs-backpack')
    CART_SHOPPING_ICON = (By.XPATH, '//*[@id="shopping_cart_container"]/a')
    CART_PRODUCT_PRICE = (By.CLASS_NAME, 'inventory_item_price')
    CART_PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")



