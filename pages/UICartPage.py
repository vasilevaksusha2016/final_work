from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from config.config import base_url

by_buy_button = "article:first-child button.product-buttons__main-action"
by_cart_button = "button.header-controls__btn[aria-label='Корзина']"
by_clear_cart = "//button[.//div[normalize-space()='Очистить корзину']]"
by_comeback_cart = "//button[.//div[normalize-space()='Восстановить корзину']]"
by_cart_count = "div.header-controls__indicator"


class CartPage:

    def __init__(self, driver) -> None:
        self.driver = driver
        self.driver.get(f"{base_url}/catalog/books-18030")
        self.wait = WebDriverWait(driver, 15)
        self.driver.maximize_window()

    @allure.step("")
    def cart_count(self):
        elements = self.driver.find_elements(By.CSS_SELECTOR, by_cart_count)
        if elements:
            return int(elements[0].text)
        return None

    @allure.step("Добавление книги в корзину")
    def add_book(self) -> None:
        for locator in [
            (By.CLASS_NAME, "popmechanic-close"),
            (By.CLASS_NAME, "chg-app-button__content"),
            (By.CSS_SELECTOR, "button.agreement-notice__button"),
        ]:
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
            except Exception:
                pass

        buy_button = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, by_buy_button))
            )

        self.driver.execute_script("arguments[0].click();", buy_button)

        self.wait.until(EC.presence_of_all_elements_located((
            By.CSS_SELECTOR, by_cart_count)))

    @allure.step("Очистка корзины")
    def clear_cart(self) -> None:
        self.wait.until(EC.element_to_be_clickable((
            By.CSS_SELECTOR, by_cart_button))).click()

        self.wait.until(EC.element_to_be_clickable((
            By.XPATH, by_clear_cart))).click()

        try:
            cart_element = self.driver.find_element(
                By.CSS_SELECTOR, by_cart_count)
            self.wait.until(EC.staleness_of(cart_element))
        except Exception:
            # если элемента нет, всё ок
            pass

    @allure.step("Восстановление корзины")
    def restore_cart(self):

        self.wait.until(EC.element_to_be_clickable((
            By.XPATH, by_comeback_cart))).click()

        self.wait.until(EC.presence_of_all_elements_located((
            By.CSS_SELECTOR, by_cart_count)))
