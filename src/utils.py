from typing import List, Dict, Any
from src.vacancies import Vacancy


def vacancies_from_json(data: List[Dict[str, Any]]):
    """Преобразует список словарей в список обьектов Vacancy"""
    vacancies = []
    for item in data:
        title = item["name"]
        url = item["alternate_url"]
        salary = item.get("salary")

        snippet = item["snippet"]["responsibility"]
        experience = item["experience"]["name"]

        vacancy = Vacancy(title, url, salary, snippet, experience)
        vacancies.append(vacancy)

    return vacancies