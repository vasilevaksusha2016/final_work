import requests
import allure
from config.config import base_api_url


class CartApi:

    def __init__(self, token: str):
        self.base_url = base_api_url
        self.session = requests.Session()
        self.session.headers = {
            "User-Agent": "Mozilla/5.0",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    @allure.step("Добавление товара с id={product_id} в корзину")
    def add_product_to_cart(self, product_id: int,
                            quantity: int = 1, city_id: int = 45):
        url = f"{self.base_url}/v1/cart/product"

        payload = {
            "id": product_id,
            "quantity": quantity,
            "customerCityId": city_id
            }

        return self.session.post(url, json=payload)

    @allure.step("Получение корзины")
    def get_cart(self, city_id: int = 45):
        url = f"{self.base_url}/v1/cart"
        params = {"customerCityId": city_id}
        return self.session.get(url, params=params)

    @allure.step("Очистка корзины")
    def clear_cart(self, city_id: int = 45):
        url = f"{self.base_url}/v1/cart"
        payload = {"deleteAll": True,
                   "customerCityId": city_id
                   }
        return self.session.delete(url, json=payload)
