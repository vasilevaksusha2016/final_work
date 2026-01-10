from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import allure
from config.config import base_url

by_search_string = "input.search-form__input[name='search']"
by_product_count = ".catalog-products-total"


class MainPage:

    def __init__(self, driver) -> None:  # -> int:
        self.driver = driver
        self.driver.get(base_url)
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Поиск книги: {book_name}")
    def search_book(self, book_name: str) -> None:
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

        click = self.driver.find_element(
            By.CSS_SELECTOR, by_search_string)
        click.send_keys(book_name)
        click.send_keys(Keys.ENTER)

    @allure.step("Получение количества найденных книг")
    def books_count(self):
        text = self.wait.until(
            EC.visibility_of_element_located((
                By.CSS_SELECTOR, by_product_count))).text

        return int(text.split()[0])
