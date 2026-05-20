from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        """Открывает указанный URL."""
        self.driver.get(url)

    def wait_for_element_visible(self, locator):
        """Ожидает, пока элемент станет видимым на странице."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator):
        """Ожидает, пока элемент станет кликабельным."""
        return self.wait.until(EC.element_to_be_clickable(locator))