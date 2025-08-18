import json
import pytest
from pathlib import Path
from src.work_file  import work_with_json  # если твой класс в файле work_with_file.py


@pytest.fixture
def temp_json_file(tmp_path: Path):
    """Фикстура создает временный json-файл для тестов."""
    file_path = tmp_path / "vacancies.json"
    file_path.write_text("[]", encoding="utf-8")
    return file_path


def test_get_data_empty(temp_json_file):
    repo = work_with_json(str(temp_json_file))
    assert repo.get_data() == []


def test_addition_data(temp_json_file):
    repo = work_with_json(str(temp_json_file))
    vacancy = {"name": "Python Developer", "salary": "100000"}

    repo.addition_data(vacancy)

    # проверяем, что запись добавилась
    data = repo.get_data()
    assert len(data) == 1
    assert data[0]["name"] == "Python Developer"

    # повторное добавление не должно дублировать
    repo.addition_data(vacancy)
    data = repo.get_data()
    assert len(data) == 1


def test_del_data(temp_json_file):
    repo = work_with_json(str(temp_json_file))
    vacancies = [
        {"name": "Python Developer", "salary": "100000"},
        {"name": "Java Developer", "salary": "120000"},
    ]

    for v in vacancies:
        repo.addition_data(v)

    # удаляем Python Developer
    repo.del_data("name", "Python Developer")
    data = repo.get_data()
    assert len(data) == 1
    assert data[0]["name"] == "Java Developer"


def test_get_data_with_invalid_json(tmp_path: Path):
    """Проверяем поведение при битом JSON"""
    bad_file = tmp_path / "broken.json"
    bad_file.write_text("{not a valid json}", encoding="utf-8")

    repo = work_with_json(str(bad_file))
    assert repo.get_data() == []  # метод должен вернуть пустой список


