from abc import ABC, abstractmethod
from http.client import responses
from typing import List, Dict

import requests


class AbstractJobParserAPI(ABC):
    """
        Абстрактный класс для работы с API сервиса с вакансиями.
        Обязывает реализовать методы подключения к API и получения вакансий
    """

    @abstractmethod
    def _connect(self):
        """Метод подключения к API"""
        pass

    @abstractmethod
    def get_vacancies(self, keyword: str) -> List[Dict]:
        """Метод получения вакансий по ключевому слову"""
        pass


class HeadHunterAPI(AbstractJobParserAPI):
    """
        Класс для работы с API hh.ru
    """

    def __init__(self, base_url: str = "https://api.hh.ru/vacancies"):
        self.__base_url = base_url


    def _connect(self):
        """Метод подключения к API"""
        response = requests.get(self.__base_url)
        response.raise_for_status()

    def get_vacancies(self, keyword: str, area: int = 1,  per_page: int = 20) -> List[Dict]:
        """Метод получения вакансий по ключевому слову"""
        self._connect()
        params = {
            "text": keyword,
            "area": area,
            "per_page": per_page
        }

        response = requests.get(self.__base_url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("items", [])

# if __name__ == "__main__":
#     api = HeadHunterAPI()
#     try:
#         vacancies = api.get_vacancies(keyword="Python разработчик", per_page=20)
#         print(f"Найдено вакансий: {len(vacancies)}")
#         for v in vacancies:
#             print(v["name"], "-", v["employer"]["name"])
#     except requests.exceptions.RequestException as e:
#         print("Ошибка при запросе:", e)
