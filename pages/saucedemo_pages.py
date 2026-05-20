from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SauceLoginPage(BasePage):
    USERNAME_INPUT = (By.CSS_SELECTOR, "input#user-name")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input#password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input#login-button")

    def login(self, username, password):
        """Авторизация на сайте."""
        self.wait_for_element_visible(self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()
        return SauceInventoryPage(self.driver)


class SauceInventoryPage(BasePage):
    CART_ICON = (By.CSS_SELECTOR, "a.shopping_cart_link")

    @staticmethod
    def get_add_to_cart_selector(item_name):
        """Динамически переводит 'Sauce Labs Backpack' -> 'button#add-to-cart-sauce-labs-backpack'."""
        formatted_name = item_name.lower().replace(" ", "-")
        return (By.CSS_SELECTOR, f"button#add-to-cart-{formatted_name}")

    def add_item_to_cart(self, item_name):
        """Добавляет товар в корзину по его названию."""
        locator = self.get_add_to_cart_selector(item_name)
        self.wait_for_element_clickable(locator).click()

    def go_to_cart(self):
        """Переходит на страницу корзины."""
        self.wait_for_element_clickable(self.CART_ICON).click()
        return SauceCartPage(self.driver)


class SauceCartPage(BasePage):
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "button#checkout")

    def proceed_to_checkout(self):
        """Нажимает кнопку Checkout."""
        self.wait_for_element_clickable(self.CHECKOUT_BUTTON).click()
        return SauceCheckoutStepOnePage(self.driver)


class SauceCheckoutStepOnePage(BasePage):
    FIRST_NAME = (By.CSS_SELECTOR, "input#first-name")
    LAST_NAME = (By.CSS_SELECTOR, "input#last-name")
    ZIP_CODE = (By.CSS_SELECTOR, "input#postal-code")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "input#continue")

    def fill_form_and_continue(self, first_name, last_name, zip_code):
        """Заполняет персональные данные и продолжает оформление."""
        self.wait_for_element_visible(self.FIRST_NAME).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.ZIP_CODE).send_keys(zip_code)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()
        return SauceCheckoutStepTwoPage(self.driver)


class SauceCheckoutStepTwoPage(BasePage):
    TOTAL_LABEL = (By.CSS_SELECTOR, "div.summary_total_label")

    def get_total_price_text(self):
        """Считывает итоговую стоимость со страницы."""
        return self.wait_for_element_visible(self.TOTAL_LABEL).text