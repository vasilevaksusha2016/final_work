from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from config.config import base_url

by_buy_button = "article:first-child button.product-buttons__main-action"
by_cart_button = "button.header-controls__btn[aria-label='Корзина']"
by_clear_cart = "//button[.//div[normalize-space()='Очистить корзину']]"
by_comeback_cart = "//button[.//div[normalize-space()='Восстановить корзину']]"


class CartPage:

    def __init__(self, driver) -> None:
        self.driver = driver
        self.driver.get(f"{base_url}/catalog/books-18030")
        self.wait = WebDriverWait(driver, 15)
        self.driver.maximize_window()

    @allure.step("Добавление книги в корзину")
    def add_book(self) -> None:
        try:
            button_1 = self.wait.until(EC.element_to_be_clickable((
                By.CLASS_NAME, "popmechanic-close")))
            button_1.click()
        except Exception:
            pass

        try:
            button_2 = self.wait.until(EC.element_to_be_clickable((
                By.CLASS_NAME, "chg-app-button__content")))
            button_2.click()
        except Exception:
            pass

        try:
            button_3 = self.wait.until(EC.element_to_be_clickable((
                By.CSS_SELECTOR, "button.agreement-notice__button")))
            button_3.click()
        except Exception:
            pass

        self.driver.find_element(By.CSS_SELECTOR, by_buy_button).click()

    @allure.step("Получение количетсва товаров в корзине")
    def cart_count(self) -> int:
        cart = self.wait.until(
            EC.visibility_of_element_located((
                By.CSS_SELECTOR, "div.header-controls__indicator")))

        return int(cart.text)

    @allure.step("Очистка корзины")
    def clear_cart(self) -> None:
        self.wait.until(EC.element_to_be_clickable((
            By.CSS_SELECTOR, by_cart_button))).click()

        self.wait.until(EC.element_to_be_clickable((
            By.XPATH, by_clear_cart))).click()

    @allure.step("Восстановление корзины")
    def restore_cart(self):
        self.wait.until(EC.element_to_be_clickable((
            By.XPATH, by_comeback_cart))).click()
