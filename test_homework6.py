import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.saucedemo_pages import SauceLoginPage


@pytest.fixture
def driver():
    """Фикстура для инициализации Chrome с полной блокировкой менеджера паролей и системных предупреждений."""
    options = Options()

    #  Отключаем менеджер паролей и автозаполнение
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "autofill.profile_enabled": False,
        "autofill.credit_card_enabled": False
    }
    options.add_experimental_option("prefs", prefs)

    #  Передаем флаги в командную строку запуска Chrome
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-gpu")

    # Исключаем индикаторы автоматизации, чтобы браузер не выбрасывал предупреждения безопасности
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()  # Требование: Закрыть браузер после выполнения теста


def test_saucedemo_purchase_total(driver):

    # ТЕСТОВЫЕ ДАННЫЕ И ПАРАМЕТРЫ

    shop_url = "https://www.saucedemo.com/"
    user_login = "standard_user"
    user_password = "secret_sauce"

    items_to_buy = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie"
    ]

    first_name_input = "Ivan"
    last_name_input = "Ivanov"
    zip_code_input = "12345"

    expected_total_price = "$58.29"


    # СЦЕНАРИЙ ТЕСТА

    login_page = SauceLoginPage(driver)

    #  Откройте сайт магазина
    login_page.open_url(shop_url)

    #  Авторизуйтесь как пользователь standard_user
    inventory_page = login_page.login(user_login, user_password)

    #  Добавьте в корзину товары
    for item in items_to_buy:
        inventory_page.add_item_to_cart(item)

    #  Перейдите в корзину
    cart_page = inventory_page.go_to_cart()

    #  Нажмите Checkout
    checkout_step_1 = cart_page.proceed_to_checkout()

    #  Заполните форму своими данными (Имя, Фамилия, Почтовый индекс)
    checkout_step_2 = checkout_step_1.fill_form_and_continue(
        first_name=first_name_input,
        last_name=last_name_input,
        zip_code=zip_code_input
    )

    #  Прочтите со страницы итоговую стоимость (Total)
    actual_total_text = checkout_step_2.get_total_price_text()

    #  Проверьте, что итоговая сумма равна $58.29
    assert expected_total_price in actual_total_text, (
        f"Ошибка! Ожидалась итоговая сумма '{expected_total_price}', "
        f"но на странице отображается: '{actual_total_text}'"
    )