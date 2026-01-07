import requests
import allure
from config.config import base_api_url


class MainApi:

    def __init__(self, token: str):
        self.url = f"{base_api_url}/v2/search/product"
        self.headers = {
            "User-Agent": "Mozilla/5.0",
            "Authorization": f"Bearer {token}"
        }

    @allure.step("Поиск книг по автору: {auth_name}")
    def search_books(self, auth_name: str, city_id: int = 45,
                     page: int = 1, per_page: int = 10):
        params = {
            "phrase": auth_name,
            "customerCityId": city_id,
            "products[page]": page,
            "products[per-page]": per_page
        }

        response = requests.get(
            url=self.url,
            headers=self.headers,
            params=params
        )

        return response
