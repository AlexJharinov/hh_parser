import pytest
from typing import List, Dict, Any
from src.utils import vacancies_from_json
from src.vacancies import Vacancy  # Импорт твоей модели Vacancy


def test_vacancies_from_json_basic():
    data: List[Dict[str, Any]] = [
        {
            "name": "Python Developer",
            "alternate_url": "https://example.com/vacancy/1",
            "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
            "snippet": {"responsibility": "Разработка приложений"},
            "experience": {"name": "От 3 до 6 лет"}
        }
    ]

    vacancies = vacancies_from_json(data)

    assert len(vacancies) == 1
    vac = vacancies[0]
    assert isinstance(vac, Vacancy)
    assert vac.title == "Python Developer"
    assert vac.url == "https://example.com/vacancy/1"
    assert vac.salary == 100000
    assert vac.description == "Разработка приложений"
    assert vac.experience == "От 3 до 6 лет"



def test_vacancies_from_json_multiple():
    data = [
        {
            "name": "Backend Developer",
            "alternate_url": "https://example.com/vacancy/2",
            "salary": None,
            "snippet": {"responsibility": "Поддержка серверной части"},
            "experience": {"name": "Без опыта"}
        },
        {
            "name": "Data Scientist",
            "alternate_url": "https://example.com/vacancy/3",
            "salary": {"from": 200000, "currency": "RUR"},
            "snippet": {"responsibility": "Моделирование данных"},
            "experience": {"name": "От 1 года до 3 лет"}
        }
    ]

    vacancies = vacancies_from_json(data)

    assert len(vacancies) == 2
    assert vacancies[0].title == "Backend Developer"
    assert vacancies[1].title == "Data Scientist"


def test_vacancies_from_json_empty():
    assert vacancies_from_json([]) == []
