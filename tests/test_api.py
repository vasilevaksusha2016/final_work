import allure
import pytest
from pages.APIMainPage import MainApi
from pages.APICartPage import CartApi
from config.config import token


@pytest.mark.api
@allure.feature("Поиск книги")
@allure.story("API: поиск по автору")
@allure.title("Поиск книг по автору на латинице")
def test_search_auth_on_eng():
    main_api = MainApi(token)

    response = main_api.search_books(auth_name="Francis Fitzgerald")

    with allure.step("Проверка статус-кода ответа"):
        assert response.status_code == 200

    main_data = response.json()

    with allure.step("Проверка, что в ответе есть список книг"):
        assert "included" in main_data
        assert len(main_data["included"]) > 0


@pytest.mark.api
@allure.feature("Поиск книги")
@allure.story("API: поиск по автору")
@allure.title("Поиск книг по автору на кириллице")
def test_search_auth_on_ru():
    main_api = MainApi(token)

    response = main_api.search_books(auth_name="Стивен Кинг")

    with allure.step("Проверка статус-кода ответа"):
        assert response.status_code == 200

    main_data = response.json()

    with allure.step("Проверка, что в ответе есть список книг"):
        assert "included" in main_data
        assert len(main_data["included"]) > 0


@pytest.mark.api
@allure.feature("Поиск книги")
@allure.story("API: поиск по автору, негативный сценарий")
@allure.title("Поиск книг по автору спецсимволами")
def test_search_book_on_symbol():
    main_api = MainApi(token)

    response = main_api.search_books(auth_name="*^&^%^%")

    with allure.step("Проверка статус-кода ответа"):
        assert response.status_code == 422


@pytest.mark.api
@allure.feature("Корзина")
@allure.story("API: работа с корзиной")
@allure.title("Добавление книги в корзину")
def test_add_book_to_cart():
    cart_api = CartApi(token)
    product_id = 2968841
    response = cart_api.add_product_to_cart(product_id)

    with allure.step("Проверка статус-кода ответа"):
        assert response.status_code == 200

    cart_response = cart_api.get_cart()

    with allure.step("Проверка статус-кода ответа"):
        assert cart_response.status_code == 200

    cart_json = cart_response.json()
    products = cart_json["products"]

    with allure.step("Проверка, что книга в корзине"):
        assert any(p["goodsId"] == product_id for p in products)


@pytest.mark.api
@allure.feature("Корзина")
@allure.story("API: работа с корзиной")
@allure.title("Добавление книги с последующим ее удалением из корзины")
def test_clear_cart():
    cart_api = CartApi(token)
    product_id = 2968841

    add_response = cart_api.add_product_to_cart(product_id)
    with allure.step("Проверка статус-кода ответа"):
        assert add_response.status_code == 200

    clear_response = cart_api.clear_cart()
    with allure.step("Проверка статус-кода ответа"):
        assert clear_response.status_code == 204

    cart_clear = cart_api.get_cart()
    with allure.step("Проверка статус-кода ответа"):
        assert cart_clear.status_code == 200

    cart_data = cart_clear.json()
    with allure.step("Проверка, что корзина пустая"):
        assert cart_data["products"] == []
