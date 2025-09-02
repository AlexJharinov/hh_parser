import pytest
from src.vacancies import Vacancy

def test_vacancy_init_with_number_salary():
    vac = Vacancy("Python Developer", "https://example.com", 120000, "Разработка приложений", "3 года")
    assert vac.title == "Python Developer"
    assert vac.url == "https://example.com"
    assert vac.salary == 120000
    assert vac.description == "Разработка приложений"
    assert vac.experience == "3 года"

def test_vacancy_init_with_dict_salary():
    salary_dict = {"from": 100000, "to": 150000, "currency": "RUR"}
    vac = Vacancy("Python Developer", "https://example.com", salary_dict, "Разработка", "3 года")
    assert vac.salary == 100000  # берём "from"

def test_vacancy_init_with_none_salary():
    vac = Vacancy("Python Developer", "https://example.com", None, "Описание", "3 года")
    assert vac.salary == 0

def test_vacancy_init_with_string_salary():
    vac = Vacancy("Python Developer", "https://example.com", "130 000 ₽", "Описание", "3 года")
    assert vac.salary == 130000

def test_vacancy_init_with_invalid_string_salary():
    with pytest.raises(ValueError, match="Некорректный формат зарплаты"):
        Vacancy("Python Developer", "https://example.com", "abc", "Описание", "3 года")

def test_vacancy_comparison():
    vac1 = Vacancy("Vac1", "url1", 100000, "Desc1", "1 год")
    vac2 = Vacancy("Vac2", "url2", 150000, "Desc2", "2 года")
    vac3 = Vacancy("Vac3", "url3", 100000, "Desc3", "3 года")

    assert vac1 < vac2
    assert vac2 > vac1
    assert vac1 == vac3
    assert vac1 != vac2

def test_vacancy_repr_and_str():
    vac = Vacancy("Python Dev", "url", 120000, "Desc", "2 года")
    assert repr(vac) == "Vacancy(title='Python Dev', salary=120000)"
    assert str(vac) == "Python Dev — 120000 (url)"
