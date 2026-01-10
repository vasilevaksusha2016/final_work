from selenium import webdriver
from pages.UIMainPage import MainPage
from pages.UICartPage import CartPage
import allure
import pytest


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver

    driver.quit()


@pytest.mark.ui
@allure.feature("Поиск книги")
@allure.story("UI: поиск по названию")
@allure.title("Поиск книги по названию на латинице")
def test_search_book_eng(driver):
    main_page = MainPage(driver)
    main_page.search_book("Python")

    with allure.step("Проверка, что книги найдены"):
        assert main_page.books_count() > 0


@pytest.mark.ui
@allure.feature("Поиск книги")
@allure.story("UI: поиск по названию")
@allure.title("Поиск книги по названию на кириллице")
def test_search_book_on_ru(driver):
    main_page = MainPage(driver)
    main_page.search_book("Гарри Поттер")

    with allure.step("Проверка, что книги найдены"):
        assert main_page.books_count() > 0


@pytest.mark.ui
@allure.feature("Корзина")
@allure.story("UI: работа с корзиной")
@allure.title("Добавление книги в корзину")
def test_add_book_to_cart(driver):
    cart_pages = CartPage(driver)
    cart_pages.add_book()

    count = cart_pages.cart_count()

    with allure.step("Проверка, что книга появилась в корзине"):
        assert count is not None and count > 0


@pytest.mark.ui
@allure.feature("Корзина")
@allure.story("UI: работа с корзиной")
@allure.title("Добавление книги и очистка корзины")
def test_clear_cart(driver):
    cart_pages = CartPage(driver)
    cart_pages.add_book()

    cart_pages.clear_cart()

    count = cart_pages.cart_count()

    with allure.step("Проверка, что корзина пуста"):
        assert count is None


@pytest.mark.ui
@allure.feature("Корзина")
@allure.story("UI: работа с корзиной")
@allure.title("Добавление, очистка и восстановление корзины")
def test_return_book_in_cart(driver):
    cart_pages = CartPage(driver)
    cart_pages.add_book()

    cart_pages.clear_cart()

    cart_pages.restore_cart()

    count = cart_pages.cart_count()

    with allure.step("Проверка, что книги вернулись в корзину"):
        assert count is not None and count > 0
